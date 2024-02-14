# Run WAFID Scraper Locally - Quick Guide

## 🎯 Why Run Locally?

Your cPanel server doesn't have Chrome installed, so the scraper can't run there. But you can:
- Use the web interface on cPanel for file management
- Run the actual scraping on your Windows machine
- Upload results back to view in the web interface

## ✅ What You Need

- Windows computer with Chrome installed
- Python 3.11+ installed
- Internet connection

## 🚀 Quick Setup (5 Minutes)

### Step 1: Install Python Packages

Open Command Prompt and run:
```bash
cd path\to\wafid\folder
pip install -r requirements.txt
```

This installs:
- Flask
- Pandas
- Selenium
- ChromeDriver Manager
- OpenPyXL

### Step 2: Prepare Your Passport List

Create a CSV or TXT file with passport numbers:

**Example: passports.csv**
```
PP#
CY5206452
AD9591413
AJ1286553
BB9393643
DK3344634
EX1886382
```

Or just a text file with one passport per line.

### Step 3: Run the Scraper

**Option A: Use the standalone script**
```bash
python scripts/Wafid_Input.py
```

**Option B: Use Python directly**
```python
from wafid_scraper import WafidScraper
import pandas as pd

# Read your passport list
df = pd.read_csv('passports.csv')

# Initialize scraper
scraper = WafidScraper(download_pdf=False, output_dir='results')

# Process records
results, pending = scraper.process_records(df, 'PP#')

# Save to Excel
excel_file = scraper.save_to_excel(results, 'results')

# Close
scraper.close()

print(f"Done! Results saved to: {excel_file}")
```

### Step 4: View Results

Results are saved in the `results/` folder with timestamp:
```
results/
  └── Medical_Status_20260211_124144/
      └── Medical_Status_11-02-2026_12-41-44.xlsx
```

---

## 📊 Complete Workflow

### 1. Upload via Web Interface
```
https://services.sattioes.com.pk/wafid/upload
→ Upload CSV or paste passport numbers
→ Download the uploaded file
```

### 2. Process Locally
```bash
# On your Windows machine
python scripts/Wafid_Input.py

# Or use the scraper directly
python -c "from wafid_scraper import WafidScraper; ..."
```

### 3. Upload Results to cPanel
```
Upload the Excel file to:
~/public_html/wafid/results/Medical_Status_YYYYMMDD_HHMMSS/
```

### 4. View in Web Interface
```
https://services.sattioes.com.pk/wafid/history
→ See your results
→ Download Excel file
```

---

## 🔧 Create a Simple Script

Save this as `process_passports.py`:

```python
#!/usr/bin/env python3
"""
Simple script to process passport numbers locally
"""
import sys
import pandas as pd
from wafid_scraper import WafidScraper
from datetime import datetime

def main():
    # Get input file from command line or use default
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    else:
        input_file = input("Enter passport list file (CSV/TXT): ").strip()
    
    print(f"\n📂 Reading file: {input_file}")
    
    # Read file
    if input_file.endswith('.txt'):
        with open(input_file, 'r') as f:
            lines = [line.strip() for line in f if line.strip()]
        df = pd.DataFrame(lines, columns=['PP#'])
        passport_col = 'PP#'
    elif input_file.endswith('.csv'):
        df = pd.read_csv(input_file)
        # Auto-detect passport column
        passport_col = next(
            (col for col in df.columns if 'passport' in col.lower() or 'pp' in col.lower()),
            df.columns[0]
        )
    else:
        df = pd.read_excel(input_file)
        passport_col = next(
            (col for col in df.columns if 'passport' in col.lower() or 'pp' in col.lower()),
            df.columns[0]
        )
    
    print(f"✅ Found {len(df)} passport numbers")
    print(f"📋 Using column: {passport_col}")
    
    # Ask for PDF download
    download_pdf = input("\n📄 Download PDFs for FIT/UNFIT results? (y/n): ").lower() == 'y'
    
    # Create output directory
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = f"results/Medical_Status_{timestamp}"
    
    print(f"\n🚀 Starting scraper...")
    print(f"📁 Results will be saved to: {output_dir}")
    
    # Initialize scraper
    scraper = WafidScraper(
        download_pdf=download_pdf,
        output_dir=output_dir,
        headless=False  # Show browser window
    )
    
    # Process records
    results, pending = scraper.process_records(df, passport_col)
    
    # Save results
    excel_file = scraper.save_to_excel(results, output_dir)
    
    # Close browser
    scraper.close()
    
    # Summary
    print(f"\n{'='*60}")
    print(f"✅ Processing Complete!")
    print(f"{'='*60}")
    print(f"📊 Total: {len(results)}")
    print(f"✅ Successful: {len(results) - len(pending)}")
    print(f"⏳ Pending: {len(pending)}")
    print(f"📄 Results: {excel_file}")
    print(f"{'='*60}\n")
    
    if pending:
        print(f"⚠️  {len(pending)} records are pending (no record found)")
        print(f"   These will need to be rechecked later.")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrupted by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
```

**Usage**:
```bash
# Interactive mode
python process_passports.py

# With file argument
python process_passports.py passports.csv
```

---

## 🎨 Features

When running locally, you get:

✅ **Visual feedback**: See Chrome browser working  
✅ **Sound notifications**: Beeps for FIT/UNFIT  
✅ **Progress tracking**: See each passport being processed  
✅ **PDF downloads**: Automatic PDF downloads (optional)  
✅ **Formatted Excel**: Professional Excel output  
✅ **Error handling**: Clear error messages  

---

## 📋 Batch Processing

Process multiple files at once:

```python
import os
from wafid_scraper import WafidScraper
import pandas as pd

# Get all CSV files in uploads folder
csv_files = [f for f in os.listdir('uploads') if f.endswith('.csv')]

scraper = WafidScraper(download_pdf=False, output_dir='results')

for csv_file in csv_files:
    print(f"\nProcessing: {csv_file}")
    df = pd.read_csv(f'uploads/{csv_file}')
    results, pending = scraper.process_records(df, 'PP#')
    excel_file = scraper.save_to_excel(results, 'results')
    print(f"Saved: {excel_file}")

scraper.close()
```

---

## 🔄 Automated Sync (Advanced)

Set up automatic sync with cPanel:

**sync_results.bat**:
```batch
@echo off
echo Syncing results to cPanel...

REM Upload results folder
pscp -r results username@services.sattioes.com.pk:/home/sattioe1/public_html/wafid/

echo Done!
pause
```

Or use FileZilla for manual upload.

---

## 🆘 Troubleshooting

### Chrome not found
```
Error: Chrome not found
Solution: Install Chrome browser
```

### ChromeDriver issues
```
Error: ChromeDriver version mismatch
Solution: Delete ~/.wdm folder and try again
```

### Module not found
```
Error: No module named 'selenium'
Solution: pip install -r requirements.txt
```

### Permission denied
```
Error: Permission denied
Solution: Run as administrator or check file permissions
```

---

## 💡 Tips

1. **Run in non-headless mode first** to see what's happening
2. **Process small batches** (10-20 passports) to test
3. **Save results frequently** in case of interruption
4. **Use good internet connection** for reliable scraping
5. **Don't close browser window** during processing

---

## 📊 Performance

**Local machine** (Windows with Chrome):
- Speed: ~5-10 seconds per passport
- Reliability: High (you control the environment)
- PDF downloads: Fast
- No server limits

**cPanel server** (without Chrome):
- Speed: N/A (can't run)
- Reliability: N/A
- PDF downloads: N/A
- Server limits: Yes

---

## 🎯 Summary

**Best approach for your setup**:

1. ✅ Use web interface for file management
2. ✅ Run scraper locally on Windows
3. ✅ Upload results to cPanel
4. ✅ View in web interface

**Advantages**:
- No Chrome installation needed on server
- Faster processing
- Better control
- No server resource limits
- Can download PDFs

---

**Ready to start?** Run `python process_passports.py` and follow the prompts!

**Need help?** Check CHROME_NOT_INSTALLED_SOLUTION.md for more details.
