# Wafid Medical Status Checker - Enhanced Web Application

A modern, intelligent Flask-based web application for checking medical status from Wafid.com with automated scheduling, analytics dashboard, and smart record management.

## 🌟 Features

### Core Features
- **Modern Responsive UI**: Beautiful, mobile-friendly interface built with Bootstrap 5
- **File Upload**: Support for Excel (.xlsx, .xls) and CSV files
- **Automated Scraping**: Intelligent bot to fetch medical results from wafid.com
- **PDF Download**: Optional automatic PDF download for FIT/UNFIT results
- **Smart Record Management**: Automatically separates records not found for later processing

### Advanced Features
- **Dashboard Analytics**: Real-time statistics and visual insights
- **Automated Scheduling**: Configurable automatic rechecking (default: every 2 hours)
- **Processing History**: Complete audit trail of all processing runs
- **Pending Records Queue**: Intelligent tracking of records awaiting results
- **Easy Navigation**: Intuitive interface with guided workflows
- **User Guidelines**: Built-in help and sample file downloads

## 📋 Requirements

- Python 3.8 or higher
- Google Chrome browser
- Internet connection

## 🚀 Installation

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Verify Chrome Installation

Make sure Google Chrome is installed on your system. The application will automatically download the appropriate ChromeDriver.

## 💻 Usage

### Starting the Application

#### Option 1: Direct Python
```bash
python app.py
```

#### Option 2: Using Batch File (Windows)
```bash
start.bat
```

The application will start on `http://localhost:5000`

### Using the Application

#### 1. Upload & Process Files

1. Navigate to **Upload & Process** page
2. Upload your Excel/CSV file containing passport numbers
3. Configure processing options:
   - Enable/disable PDF downloads
4. Click **Start Processing**
5. Download results when complete

#### 2. File Format

Your input file should have a column named one of:
- `Passport No`
- `Passport`
- `Passport Number`
- `PP#`
- `PASSPORT #`

**Sample Format:**
```
Passport No | Name (Optional)
AB1234567   | John Doe
CD9876543   | Jane Smith
```

#### 3. Dashboard

View real-time statistics:
- Total records processed
- Successful retrievals
- Pending records
- Schedule status

#### 4. Schedule Management

Configure automated checking:
1. Go to **Schedule** page
2. Enable automatic schedule
3. Set check interval (1-24 hours)
4. Enable auto-PDF download if needed
5. Save configuration

Pending records will be automatically rechecked at the specified interval.

#### 5. History

View complete processing history:
- All past runs
- Success rates
- Download previous results
- Overall statistics

## 📁 Project Structure

```
wafid-medical-checker/
├── app.py                  # Main Flask application
├── wafid_scraper.py       # Selenium scraper module
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/            # HTML templates
│   ├── base.html        # Base template
│   ├── index.html       # Dashboard
│   ├── upload.html      # Upload page
│   ├── schedule.html    # Schedule management
│   └── history.html     # Processing history
├── static/              # Static files
│   └── css/
│       └── style.css    # Custom styles
├── uploads/             # Uploaded files (auto-created)
├── results/             # Processing results (auto-created)
└── data/               # Application data (auto-created)
    ├── config.json     # Configuration
    ├── pending_records.json  # Pending records
    └── history.json    # Processing history
```

## 🎯 Key Features Explained

### Intelligent Record Management

- **Automatic Separation**: Records not found are automatically saved to pending queue
- **Smart Retry**: Pending records are rechecked based on schedule
- **Status Tracking**: Each record maintains its processing history

### Automated Scheduling

- **Configurable Intervals**: Choose from 1 to 24 hours
- **Background Processing**: Runs automatically without user intervention
- **Smart Updates**: Only processes pending records to save time

### PDF Management

- **Selective Download**: Only downloads PDFs for FIT/UNFIT results
- **Organized Storage**: PDFs saved in timestamped folders
- **Optional Feature**: Can be enabled/disabled per processing run

### Dashboard Analytics

- **Real-time Stats**: Live updates of processing metrics
- **Recent Activity**: Quick view of last 5 processing runs
- **Visual Indicators**: Color-coded status badges
- **Quick Actions**: One-click access to common tasks

## 🔧 Configuration

### Schedule Settings

Edit via web interface or manually in `data/config.json`:

```json
{
  "schedule_enabled": true,
  "schedule_interval_hours": 2,
  "auto_download_pdf": false,
  "last_run": "2024-01-15T10:30:00"
}
```

### Application Settings

In `app.py`, you can modify:
- `MAX_CONTENT_LENGTH`: Maximum upload file size (default: 16MB)
- `UPLOAD_FOLDER`: Upload directory
- `RESULTS_FOLDER`: Results directory

## 🛡️ Security Features

- Secure file upload with validation
- File type restrictions (.xlsx, .xls, .csv only)
- Secure filename handling
- Session-based file tracking
- Input sanitization

## 🐛 Troubleshooting

### Chrome Driver Issues
If you encounter ChromeDriver errors:
1. Ensure Chrome browser is installed
2. Check internet connection (driver downloads automatically)
3. Try running with administrator privileges

### File Upload Errors
- Verify file format (Excel or CSV)
- Check file has correct column names
- Ensure file size is under 16MB

### Schedule Not Running
- Verify schedule is enabled in configuration
- Check application is running continuously
- Review logs for errors

### No Records Found
- Verify passport numbers are correct
- Check internet connection
- Ensure wafid.com is accessible
- Records may genuinely not exist yet (will retry automatically)

## 📊 Sample Files

Download sample files from the application:
1. Go to **Upload & Process** page
2. Scroll to "Sample File" section
3. Click **Download Sample File**

## 🔄 Updates & Maintenance

### Updating Dependencies
```bash
pip install -r requirements.txt --upgrade
```

### Clearing Data
To reset the application:
```bash
# Delete data files
rm -rf data/
rm -rf uploads/
rm -rf results/
```

## 📝 Notes

- Keep the application running for scheduled checks to work
- Results are saved with timestamps for easy tracking
- Pending records persist across application restarts
- All processing is logged in history for audit purposes

## 🤝 Support

For issues or questions:
1. Check the built-in guidelines (click ? button)
2. Review this README
3. Check application logs
4. Verify all requirements are installed

## 📄 License

This application is provided as-is for medical status checking purposes.

## ⚠️ Disclaimer

This tool is for legitimate medical status checking only. Users are responsible for:
- Ensuring they have authorization to check passport records
- Complying with data protection regulations
- Using the tool ethically and legally

---

**Version**: 2.0  
**Last Updated**: 2024  
**Built with**: Flask, Selenium, Bootstrap 5
