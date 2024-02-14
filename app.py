import os
import json
import time
import sys
import traceback
from datetime import datetime, timedelta
from flask import Flask, render_template, request, jsonify, send_file, session
from werkzeug.utils import secure_filename

# Python 3.7 compatibility
try:
    from typing import Dict, List, Any
except ImportError:
    pass

app = Flask(__name__)
app.secret_key = 'wafid-medical-checker-secret-key-2024'

# Try network path first, fallback to local
network_base = r'\\COUNTER3\Shared Data\wafid_automated_data'
if os.path.exists(network_base):
    app.config['UPLOAD_FOLDER'] = os.path.join(network_base, 'uploads')
    app.config['RESULTS_FOLDER'] = os.path.join(network_base, 'results')
    app.config['DATA_FOLDER'] = os.path.join(network_base, 'data')
    print(f"Using network storage: {network_base}")
else:
    app.config['UPLOAD_FOLDER'] = 'uploads'
    app.config['RESULTS_FOLDER'] = 'results'
    app.config['DATA_FOLDER'] = 'data'
    print("Network storage not available, using local storage")

app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create necessary directories
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['RESULTS_FOLDER'], exist_ok=True)
os.makedirs(app.config['DATA_FOLDER'], exist_ok=True)

# Import optional modules with error handling
try:
    import pandas as pd
except ImportError as e:
    print(f"Warning: pandas not installed: {e}")
    pd = None

try:
    from threading import Thread
    import schedule
except ImportError as e:
    print(f"Warning: schedule not installed: {e}")
    Thread = None
    schedule = None

try:
    from pathlib import Path
except ImportError:
    Path = None

# Import the scraper module with error handling
# Try Selenium first (works better locally)
try:
    from wafid_scraper import WafidScraper
    print("Using Selenium-based scraper (requires Chrome)")
except ImportError as e:
    print(f"Warning: wafid_scraper not available: {e}")
    try:
        from wafid_scraper_requests import WafidScraper
        print("Using requests-based scraper (no Chrome needed)")
    except ImportError as e2:
        print(f"Warning: wafid_scraper_requests not available: {e2}")
        WafidScraper = None

# Global scheduler state
scheduler_running = False
scheduler_thread = None

def load_config():
    """Load application configuration"""
    try:
        config_file = os.path.join(app.config['DATA_FOLDER'], 'config.json')
        default_config = {
            'schedule_enabled': False,
            'schedule_interval_hours': 2,
            'auto_download_pdf': False,
            'last_run': None,
            'storage_paths': {
                'data_dir': app.config['DATA_FOLDER'],
                'uploads_dir': app.config['UPLOAD_FOLDER'],
                'results_dir': app.config['RESULTS_FOLDER']
            }
        }
        
        if os.path.exists(config_file):
            with open(config_file, 'r') as f:
                loaded_config = json.load(f)
                # Merge with defaults
                default_config.update(loaded_config)
                return default_config
        
        return default_config
    except Exception as e:
        print(f"Error loading config: {e}")
        return {
            'schedule_enabled': False,
            'schedule_interval_hours': 2,
            'auto_download_pdf': False,
            'last_run': None,
            'storage_paths': {
                'data_dir': app.config.get('DATA_FOLDER', 'data'),
                'uploads_dir': app.config.get('UPLOAD_FOLDER', 'uploads'),
                'results_dir': app.config.get('RESULTS_FOLDER', 'results')
            }
        }

def save_config(config):
    """Save application configuration"""
    config_file = os.path.join(app.config['DATA_FOLDER'], 'config.json')
    with open(config_file, 'w') as f:
        json.dump(config, f, indent=2)

def load_pending_records():
    """Load records that need to be rechecked"""
    pending_file = os.path.join(app.config['DATA_FOLDER'], 'pending_records.json')
    if os.path.exists(pending_file):
        with open(pending_file, 'r') as f:
            return json.load(f)
    return []

def save_pending_records(records):
    """Save records that need to be rechecked"""
    pending_file = os.path.join(app.config['DATA_FOLDER'], 'pending_records.json')
    with open(pending_file, 'w') as f:
        json.dump(records, f, indent=2)

def load_history():
    """Load processing history"""
    history_file = os.path.join(app.config['DATA_FOLDER'], 'history.json')
    if os.path.exists(history_file):
        with open(history_file, 'r') as f:
            return json.load(f)
    return []

def save_history(entry):
    """Save processing history entry"""
    history = load_history()
    history.insert(0, entry)
    # Keep only last 50 entries
    history = history[:50]
    history_file = os.path.join(app.config['DATA_FOLDER'], 'history.json')
    with open(history_file, 'w') as f:
        json.dump(history, f, indent=2)

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@app.route('/upload')
def upload_page():
    """Upload page"""
    return render_template('upload.html')

@app.route('/schedule')
def schedule_page():
    """Schedule management page"""
    config = load_config()
    pending = load_pending_records()
    return render_template('schedule.html', config=config, pending_count=len(pending))

@app.route('/history')
def history_page():
    """History page"""
    history = load_history()
    return render_template('history.html', history=history)

@app.route('/settings')
def settings_page():
    """Settings page for configuring storage paths"""
    config = load_config()
    return render_template('settings.html', config=config)

@app.route('/api/upload', methods=['POST'])
def upload_file():
    """Handle file upload and processing"""
    if not pd:
        return jsonify({'error': 'pandas library not installed'}), 500
    
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not file.filename.endswith(('.xlsx', '.xls', '.csv', '.txt')):
        return jsonify({'error': 'Invalid file format. Please upload Excel, CSV, or TXT file'}), 400
    
    try:
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Read file based on extension
        if filename.endswith('.txt'):
            # Read text file - each line is a passport number
            with open(filepath, 'r') as f:
                lines = [line.strip() for line in f.readlines() if line.strip()]
            
            # Create DataFrame with passport numbers
            df = pd.DataFrame(lines, columns=['PP#'])
            passport_column = 'PP#'
        
        elif filename.endswith('.csv'):
            df = pd.read_csv(filepath)
        else:
            df = pd.read_excel(filepath)
        
        # Detect passport column - support various formats
        passport_column = next(
            (col for col in df.columns if col.strip().lower() in 
             {'passport no', 'passport', 'passport#', 'pp#', 'pp', 'ppno', 'passport number',
              'passportno', 'pp #', 'pp no', 'passport #', 'passport_no', 'passport_number'}), None)
        
        if not passport_column:
            # If no column found, assume first column contains passport numbers
            passport_column = df.columns[0]
            print(f"No standard passport column found, using first column: {passport_column}")
        
        # Clean passport numbers - remove extra spaces
        df[passport_column] = df[passport_column].astype(str).str.strip()
        
        # Remove empty rows
        df = df[df[passport_column].str.len() > 0]
        
        session['uploaded_file'] = filepath
        session['passport_column'] = passport_column
        
        return jsonify({
            'success': True,
            'filename': filename,
            'total_records': len(df),
            'passport_column': passport_column
        })
    
    except Exception as e:
        print(f"Upload error: {e}")
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/upload-text', methods=['POST'])
def upload_text():
    """Handle pasted text with passport numbers"""
    if not pd:
        return jsonify({'error': 'pandas library not installed'}), 500
    
    try:
        # Log request details for debugging
        print(f"Content-Type: {request.content_type}")
        print(f"Is JSON: {request.is_json}")
        print(f"Request data: {request.data}")
        
        # Get data from request - handle both JSON and form data
        text = None
        if request.is_json:
            data = request.get_json(silent=True)
            if data:
                text = data.get('text', '').strip()
                print(f"Got text from JSON: {len(text) if text else 0} chars")
        
        if not text:
            # Try form data
            text = request.form.get('text', '').strip()
            if text:
                print(f"Got text from form: {len(text)} chars")
        
        if not text:
            # Try raw data
            try:
                import json as json_module
                data = json_module.loads(request.data.decode('utf-8'))
                text = data.get('text', '').strip()
                if text:
                    print(f"Got text from raw data: {len(text)} chars")
            except:
                pass
        
        if not text:
            print("No text found in request")
            return jsonify({'error': 'No text provided'}), 400
        
        # Split by newlines and clean
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        
        if not lines:
            return jsonify({'error': 'No valid passport numbers found'}), 400
        
        print(f"Found {len(lines)} passport numbers")
        
        # Create DataFrame
        df = pd.DataFrame(lines, columns=['PP#'])
        
        # Save to temporary file
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"pasted_passports_{timestamp}.csv"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        df.to_csv(filepath, index=False)
        
        session['uploaded_file'] = filepath
        session['passport_column'] = 'PP#'
        
        print(f"Successfully saved {len(lines)} records to {filename}")
        
        return jsonify({
            'success': True,
            'filename': filename,
            'total_records': len(df),
            'passport_column': 'PP#'
        })
    
    except Exception as e:
        print(f"Upload text error: {e}")
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/process', methods=['POST'])
def process_records():
    """Process uploaded records"""
    if not WafidScraper:
        return jsonify({'error': 'WafidScraper module not available. Please ensure wafid_scraper.py is uploaded.'}), 500
    
    if not pd:
        return jsonify({'error': 'pandas library not installed'}), 500
    
    if 'uploaded_file' not in session:
        return jsonify({'error': 'No file uploaded'}), 400
    
    try:
        # Get request data safely
        data = None
        if request.is_json:
            data = request.get_json(silent=True)
        
        download_pdf = False
        if data:
            download_pdf = data.get('download_pdf', False)
        
        filepath = session.get('uploaded_file')
        passport_column = session.get('passport_column')
        
        if not filepath:
            return jsonify({'error': 'No file uploaded in session'}), 400
        
        if not passport_column:
            return jsonify({'error': 'Passport column not found in session'}), 400
        
        # Create results directory
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        result_dir = os.path.join(app.config['RESULTS_FOLDER'], f"Medical_Status_{timestamp}")
        os.makedirs(result_dir, exist_ok=True)
        
        # Initialize scraper with error handling
        try:
            scraper = WafidScraper(download_pdf=download_pdf, output_dir=result_dir)
        except Exception as scraper_error:
            print(f"Scraper initialization error: {scraper_error}")
            traceback.print_exc()
            return jsonify({'error': f'Failed to initialize scraper: {str(scraper_error)}. Chrome/Selenium may not be available on this server.'}), 500
        
        # Read input file
        if filepath.endswith('.csv'):
            df = pd.read_csv(filepath)
        else:
            df = pd.read_excel(filepath)
        
        # Process records
        results, pending = scraper.process_records(df, passport_column)
        
        # Save results to Excel
        excel_file = scraper.save_to_excel(results, result_dir)
        
        # Find downloaded PDFs
        pdf_files = {}
        for file in os.listdir(result_dir):
            if file.endswith('.pdf'):
                # Extract passport number from filename
                passport_no = file.replace('.pdf', '')
                pdf_files[passport_no] = file
        
        # Add PDF info to results
        for result in results:
            passport_no = result.get('Passport No', '')
            if passport_no in pdf_files:
                result['pdf_file'] = pdf_files[passport_no]
            else:
                result['pdf_file'] = None
        
        # Save pending records for later processing
        if pending:
            save_pending_records(pending)
        
        # Store results in session for table view
        session['last_results'] = results
        session['last_result_file'] = os.path.basename(excel_file) if excel_file else None
        
        # Save to history
        history_entry = {
            'timestamp': datetime.now().isoformat(),
            'filename': os.path.basename(filepath),
            'total_records': len(df),
            'successful': len(results) - len(pending),
            'pending': len(pending),
            'result_file': os.path.basename(excel_file) if excel_file else None
        }
        save_history(history_entry)
        
        scraper.close()
        
        return jsonify({
            'success': True,
            'total': len(results),
            'successful': len(results) - len(pending),
            'pending': len(pending),
            'result_file': os.path.basename(excel_file) if excel_file else None,
            'result_dir': result_dir,
            'results': results  # Include results data for table view
        })
    
    except Exception as e:
        print(f"Process error: {e}")
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/dashboard-stats')
def dashboard_stats():
    """Get dashboard statistics"""
    history = load_history()
    pending = load_pending_records()
    config = load_config()
    
    total_processed = sum(h.get('total_records', 0) for h in history)
    total_successful = sum(h.get('successful', 0) for h in history)
    total_pending = len(pending)
    
    recent_runs = history[:5]
    
    return jsonify({
        'total_processed': total_processed,
        'total_successful': total_successful,
        'total_pending': total_pending,
        'recent_runs': recent_runs,
        'schedule_enabled': config.get('schedule_enabled', False),
        'schedule_interval': config.get('schedule_interval_hours', 2)
    })

@app.route('/api/config', methods=['GET', 'POST'])
def manage_config():
    """Get or update configuration"""
    if request.method == 'GET':
        return jsonify(load_config())
    
    elif request.method == 'POST':
        try:
            config = load_config()
            data = request.get_json(silent=True)
            
            if not data:
                return jsonify({'error': 'No data provided'}), 400
            
            config.update(data)
            save_config(config)
            
            # Restart scheduler if needed
            if config.get('schedule_enabled'):
                start_scheduler()
            else:
                stop_scheduler()
            
            return jsonify({'success': True, 'config': config})
        except Exception as e:
            print(f"Config save error: {e}")
            traceback.print_exc()
            return jsonify({'error': str(e)}), 500

@app.route('/api/pending-records', methods=['GET', 'DELETE'])
def manage_pending_records():
    """Get or clear pending records"""
    if request.method == 'GET':
        pending = load_pending_records()
        return jsonify(pending)
    elif request.method == 'DELETE':
        save_pending_records([])
        return jsonify({'success': True, 'message': 'All pending records cleared'})

@app.route('/api/process-pending', methods=['POST'])
def process_pending():
    """Process pending records"""
    if not WafidScraper:
        return jsonify({'error': 'wafid_scraper module not available'}), 500
    
    try:
        pending = load_pending_records()
        if not pending:
            return jsonify({'error': 'No pending records'}), 400
        
        config = load_config()
        download_pdf = config.get('auto_download_pdf', False)
        
        # Create results directory
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        result_dir = os.path.join(app.config['RESULTS_FOLDER'], f"Pending_Recheck_{timestamp}")
        os.makedirs(result_dir, exist_ok=True)
        
        # Initialize scraper
        scraper = WafidScraper(download_pdf=download_pdf, output_dir=result_dir)
        
        # Process pending records
        results = []
        still_pending = []
        
        for record in pending:
            result = scraper.check_single_passport(record['passport_no'])
            if result and result.get('Status') != 'No Record':
                results.append(result)
            else:
                still_pending.append(record)
        
        # Save results
        if results:
            excel_file = scraper.save_to_excel(results, result_dir)
        
        # Update pending records
        save_pending_records(still_pending)
        
        # Update config
        config['last_run'] = datetime.now().isoformat()
        save_config(config)
        
        scraper.close()
        
        return jsonify({
            'success': True,
            'processed': len(results),
            'still_pending': len(still_pending)
        })
    
    except Exception as e:
        print(f"Process pending error: {e}")
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/download/<path:filename>')
def download_result(filename):
    """Download result file (Excel or PDF)"""
    try:
        config = load_config()
        results_dir = config['storage_paths']['results_dir']
        
        # Find file in results folder
        for root, dirs, files in os.walk(results_dir):
            if filename in files:
                return send_file(os.path.join(root, filename), as_attachment=True)
        return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/view-pdf/<path:filename>')
def view_pdf(filename):
    """View PDF in browser"""
    try:
        config = load_config()
        results_dir = config['storage_paths']['results_dir']
        
        # Find PDF in results folder
        for root, dirs, files in os.walk(results_dir):
            if filename in files:
                return send_file(
                    os.path.join(root, filename),
                    mimetype='application/pdf',
                    as_attachment=False
                )
        return jsonify({'error': 'PDF not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def scheduled_job():
    """Run scheduled check for pending records"""
    print(f"Running scheduled check at {datetime.now()}")
    pending = load_pending_records()
    if pending:
        # This would trigger the process_pending endpoint
        # In production, you'd call the function directly
        pass

def start_scheduler():
    """Start the scheduler"""
    global scheduler_running, scheduler_thread
    
    if not schedule or not Thread:
        print("Warning: schedule module not available, skipping scheduler")
        return
    
    if scheduler_running:
        return
    
    try:
        config = load_config()
        interval = config.get('schedule_interval_hours', 2)
        
        schedule.clear()
        schedule.every(interval).hours.do(scheduled_job)
        
        def run_scheduler():
            while scheduler_running:
                schedule.run_pending()
                time.sleep(60)
        
        scheduler_running = True
        scheduler_thread = Thread(target=run_scheduler, daemon=True)
        scheduler_thread.start()
    except Exception as e:
        print(f"Error starting scheduler: {e}")

def stop_scheduler():
    """Stop the scheduler"""
    global scheduler_running
    scheduler_running = False
    if schedule:
        try:
            schedule.clear()
        except:
            pass

# cPanel WSGI Configuration
# Remove the if __name__ == '__main__' block for cPanel deployment
# The application is now WSGI-compatible and will be served by cPanel's Python application handler

# Initialize scheduler on startup (optional - can be disabled in config)
try:
    config = load_config()
    if config.get('schedule_enabled'):
        start_scheduler()
except Exception as e:
    print(f"Warning: Could not start scheduler: {e}")


# Local development server
if __name__ == '__main__':
    print("="*60)
    print("Wafid Medical Status Checker - Local Server")
    print("="*60)
    print()
    print("Server starting...")
    print("Open your browser and go to: http://localhost:5000")
    print()
    print("Press Ctrl+C to stop the server")
    print("="*60)
    print()
    
    app.run(debug=True, host='0.0.0.0', port=5000)
