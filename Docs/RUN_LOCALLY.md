# Run Wafid Medical Checker Locally

## Quick Start (3 Steps)

### Step 1: Install Dependencies
```bash
install.bat
```
This will:
- Check if Python is installed
- Create virtual environment
- Install all required packages
- Create necessary folders

### Step 2: Start the Application
```bash
start.bat
```
This will:
- Activate virtual environment
- Start Flask web server
- Open at http://localhost:5000

### Step 3: Open in Browser
```bash
open_browser.bat
```
Or manually go to: http://localhost:5000

---

## What's Running

✓ **Flask Web Application** - Full web interface
✓ **Selenium Scraper** - Works with Chrome for actual scraping
✓ **Local Database** - Stores history and configuration

---

## Using the Application

### Upload & Process Page
1. Go to http://localhost:5000/upload
2. Choose method:
   - **Upload File**: Excel, CSV, or TXT file with passport numbers
   - **Paste Text**: Copy/paste passport numbers directly
3. Enable/disable PDF download
4. Click "Start Processing"
5. View results table
6. Download Excel report

### History Page
- View all past processing runs
- Download previous results
- See success rates

### Schedule Page
- Configure automatic rechecking
- Manage pending records
- Set check intervals

---

## Features

### File Upload
- Supports: .xlsx, .xls, .csv, .txt
- Auto-detects passport column
- Handles various formats

### Paste Text
- One passport per line
- No formatting needed
- Quick and easy

### Results
- Real-time processing
- Color-coded status badges:
  - 🟢 Green = FIT
  - 🔴 Red = UNFIT
  - 🟡 Yellow = Pending
  - ⚪ Gray = No Record
- Downloadable Excel reports
- PDF certificates (for FIT results)

### Data Extracted
- Full Name
- Gender
- Marital Status
- Nationality
- Medical Center
- Exam Date
- Medical Status

---

## Folder Structure

```
wafid/
├── uploads/          # Uploaded files
├── results/          # Generated Excel reports
├── data/             # Configuration and history
│   ├── config.json
│   ├── history.json
│   └── pending_records.json
├── templates/        # HTML templates
├── static/           # CSS/JS files
└── venv/             # Virtual environment
```

---

## Troubleshooting

### Port Already in Use
If port 5000 is busy:
1. Stop the running process
2. Or change port in app.py (line with `app.run`)

### Chrome Not Found
Selenium needs Chrome browser:
1. Install Google Chrome
2. Restart application

### Module Not Found
If you see import errors:
```bash
venv\Scripts\activate
pip install -r requirements.txt
```

### Can't Connect to Wafid
Check your internet connection:
- Open https://wafid.com in browser
- If it works, the scraper should work too

---

## Stopping the Application

Press `Ctrl+C` in the terminal where the app is running

Or close the terminal window

---

## Command Reference

### Install Everything
```bash
install.bat
```

### Start Application
```bash
start.bat
```

### Open Browser
```bash
open_browser.bat
```

### Manual Start (Advanced)
```bash
venv\Scripts\activate
python app.py
```

### Install Single Package
```bash
venv\Scripts\activate
pip install package-name
```

### Update All Packages
```bash
venv\Scripts\activate
pip install --upgrade -r requirements.txt
```

---

## URLs

- **Homepage**: http://localhost:5000/
- **Upload**: http://localhost:5000/upload
- **History**: http://localhost:5000/history
- **Schedule**: http://localhost:5000/schedule

---

## Tips

1. **Keep Terminal Open**: Don't close the terminal while using the app
2. **Use Chrome**: Selenium works best with Chrome browser
3. **Check Results Folder**: Excel files saved in `results/` folder
4. **Enable PDF Download**: Toggle ON to download certificates for FIT results
5. **Batch Processing**: Can process hundreds of passports at once

---

## Production Deployment

To deploy on cPanel server:
1. Upload files to server
2. Remove the `if __name__ == '__main__'` block from app.py
3. Use passenger_wsgi.py as entry point
4. See COMPLETE_WORKING_SOLUTION.txt for details

---

## Support

**Developer**: Muhammad Siddique | SCT
**Phone**: +92 331 5868 725
**Email**: siddique.dea@gmail.com

---

## Status

✓ **Working Locally** - Full functionality
✓ **Selenium Scraper** - Extracts all data correctly
✓ **Web Interface** - Professional UI
✓ **Excel Reports** - Formatted and ready to share

**Last Updated**: February 11, 2026
