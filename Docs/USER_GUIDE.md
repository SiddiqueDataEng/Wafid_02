# Wafid Medical Status Checker - User Guide

## Table of Contents
1. [Getting Started](#getting-started)
2. [Dashboard Overview](#dashboard-overview)
3. [Uploading Files](#uploading-files)
4. [Processing Records](#processing-records)
5. [Schedule Management](#schedule-management)
6. [Viewing History](#viewing-history)
7. [Tips & Best Practices](#tips--best-practices)
8. [Troubleshooting](#troubleshooting)

---

## Getting Started

### First Time Setup

1. **Install the Application**
   - Run `install.bat` to install all dependencies
   - Wait for installation to complete

2. **Start the Application**
   - Double-click `start.bat` OR
   - Run `python app.py` from command line
   - Application opens at `http://localhost:5000`

3. **View Guidelines**
   - Click the blue **?** button (bottom-right corner)
   - Read the quick start guide
   - Download sample file to understand format

---

## Dashboard Overview

The dashboard is your command center showing:

### Statistics Cards
- **Total Processed**: All records checked since installation
- **Successful**: Records with results found
- **Pending**: Records waiting for results
- **Schedule Status**: Current automation status

### Quick Actions
- **Upload New File**: Start a new processing batch
- **Process Pending**: Manually recheck pending records
- **Configure Schedule**: Set up automated checking

### Recent Activity
- Last 5 processing runs
- Quick download links for results
- Success/pending counts per run

---

## Uploading Files

### Supported File Formats
- Excel: `.xlsx`, `.xls`
- CSV: `.csv`
- Maximum size: 16MB

### Required Column Format

Your file MUST have a column with one of these names:
- `Passport No`
- `Passport`
- `Passport Number`
- `PP#`
- `PASSPORT #`

### Sample File Structure

```
| Passport No | Name          | Remarks        |
|-------------|---------------|----------------|
| AB1234567   | John Doe      | Employee 001   |
| CD9876543   | Jane Smith    | Employee 002   |
| EF5432109   | Bob Johnson   | Employee 003   |
```

**Note**: Only the passport column is required. Other columns are optional.

### Upload Methods

#### Method 1: Drag & Drop
1. Go to **Upload & Process** page
2. Drag your file to the upload area
3. Drop to upload

#### Method 2: Browse
1. Click **Browse Files** button
2. Select your file
3. Click Open

### After Upload
- File is validated automatically
- Total records count is shown
- Detected passport column is displayed
- Proceed to processing options

---

## Processing Records

### Step-by-Step Process

1. **Upload File** (see above)

2. **Configure Options**
   - **Download PDF Reports**: Enable to auto-download PDFs for FIT/UNFIT results
   - Leave disabled for faster processing

3. **Start Processing**
   - Click **Start Processing** button
   - Progress bar shows status
   - Do NOT close browser during processing

4. **View Results**
   - Processing complete notification
   - Statistics summary displayed
   - Download button available

5. **Download Results**
   - Click **Download Results** button
   - Excel file with formatted results
   - Includes all checked records

### What Happens During Processing?

1. **Initialization**: Browser automation starts
2. **Record Checking**: Each passport is checked on wafid.com
3. **Data Extraction**: Name, medical center, exam date, status
4. **PDF Download**: If enabled and status is FIT/UNFIT
5. **Result Compilation**: All data saved to Excel
6. **Pending Tracking**: Records not found are saved for retry

### Understanding Results

#### Result Columns
- **Sr#**: Serial number
- **Passport No**: Passport number checked
- **Name**: Person's name (if found)
- **Medical Center**: Where exam was conducted
- **Medical Exam Date**: Date of examination
- **Status**: FIT, UNFIT, or No Record

#### Status Types
- **FIT**: Medical examination passed
- **UNFIT**: Medical examination failed
- **No Record**: Not found in system (will retry automatically)
- **Error**: Technical error during checking

---

## Schedule Management

### Why Use Scheduling?

Medical results may not be available immediately. Scheduling automatically rechecks pending records without manual intervention.

### Setting Up Schedule

1. **Navigate to Schedule Page**
   - Click **Schedule** in navigation

2. **Enable Schedule**
   - Toggle **Enable Automatic Schedule** ON

3. **Set Check Interval**
   - Choose from 1 to 24 hours
   - **Recommended**: 2 hours (default)
   - More frequent = faster updates, more system usage

4. **Configure PDF Download**
   - Toggle **Auto-Download PDFs** if needed
   - Applies to scheduled checks

5. **Save Configuration**
   - Click **Save Configuration**
   - Schedule starts immediately

### How Schedule Works

1. **Pending Records Queue**
   - Records not found are added automatically
   - Each record tracks when it was added

2. **Automatic Checking**
   - System checks pending records at set interval
   - Runs in background while app is running

3. **Result Updates**
   - Found records are removed from pending
   - Results saved to new Excel file
   - History updated automatically

4. **Notifications**
   - Check history page for results
   - Download files from history

### Managing Pending Records

#### View Pending
- Schedule page shows all pending records
- Displays passport number and date added

#### Manual Check
- Click **Check Pending Records Now**
- Processes all pending immediately
- Useful for urgent checks

#### Clear Pending
- Click **Clear All Pending Records**
- Removes all from queue
- Use if records are no longer needed

---

## Viewing History

### History Page Features

- **Complete Audit Trail**: All processing runs
- **Detailed Statistics**: Per-run metrics
- **Success Rates**: Visual progress bars
- **Download Links**: Access all past results

### History Information

Each entry shows:
- **Date & Time**: When processing occurred
- **File Name**: Original uploaded file
- **Total Records**: Number processed
- **Successful**: Records found
- **Pending**: Records not found
- **Success Rate**: Percentage with visual bar
- **Download**: Link to result file

### Summary Statistics

Bottom of page shows:
- **Total Runs**: All processing batches
- **Total Records**: All records ever checked
- **Total Successful**: All found records
- **Total Pending**: Current pending count

---

## Tips & Best Practices

### File Preparation
✅ **DO:**
- Use consistent column naming
- Remove empty rows
- Verify passport numbers are correct
- Keep file size reasonable (<1000 records per batch)

❌ **DON'T:**
- Mix different passport formats
- Include special characters in passport numbers
- Upload corrupted files
- Process same records repeatedly

### Processing Optimization
- **Small Batches**: Process 50-100 records at a time for faster results
- **Off-Peak Hours**: Process during low-traffic times
- **PDF Downloads**: Only enable when needed (slows processing)
- **Schedule Wisely**: 2-4 hours is optimal for most cases

### Data Management
- **Regular Cleanup**: Download and archive old results
- **Backup Important Files**: Save critical results externally
- **Monitor Pending**: Check pending queue regularly
- **Review History**: Track success rates over time

### System Maintenance
- **Keep App Running**: For scheduled checks to work
- **Stable Internet**: Required for web scraping
- **Chrome Updated**: Keep browser current
- **Disk Space**: Ensure adequate space for results

---

## Troubleshooting

### Common Issues

#### 1. Upload Fails
**Problem**: File won't upload  
**Solutions**:
- Check file format (Excel or CSV only)
- Verify file size (<16MB)
- Ensure file isn't corrupted
- Try different browser

#### 2. No Passport Column Found
**Problem**: "No valid Passport Number column found"  
**Solutions**:
- Rename column to "Passport No"
- Check for typos in column name
- Ensure column has data
- Remove extra spaces

#### 3. Processing Stuck
**Problem**: Progress bar not moving  
**Solutions**:
- Wait 2-3 minutes (may be loading)
- Check internet connection
- Refresh page and restart
- Check if wafid.com is accessible

#### 4. Schedule Not Working
**Problem**: Pending records not being checked  
**Solutions**:
- Verify schedule is enabled
- Ensure app is running
- Check last run time in config
- Restart application

#### 5. Chrome Driver Error
**Problem**: "ChromeDriver not found" or similar  
**Solutions**:
- Ensure Chrome browser is installed
- Check internet connection (driver downloads automatically)
- Run as administrator
- Reinstall dependencies: `pip install -r requirements.txt --upgrade`

#### 6. All Records Show "No Record"
**Problem**: Every passport returns no record  
**Solutions**:
- Verify passport numbers are correct
- Check if wafid.com is accessible
- Try manual check on wafid.com website
- Records may genuinely not exist yet

#### 7. PDF Not Downloading
**Problem**: PDFs not saving despite being enabled  
**Solutions**:
- Check download folder permissions
- Verify status is FIT or UNFIT (only these download PDFs)
- Ensure popup blocker isn't interfering
- Check disk space

### Error Messages

#### "No file uploaded"
- Upload a file before processing
- Session may have expired - refresh and re-upload

#### "Invalid file format"
- Only .xlsx, .xls, .csv are supported
- Convert file to supported format

#### "Processing failed"
- Check internet connection
- Verify wafid.com is accessible
- Try with smaller batch
- Check application logs

#### "Failed to save"
- Check disk space
- Verify folder permissions
- Close any open result files

### Getting Help

If issues persist:

1. **Check Logs**
   - Look at console output
   - Note any error messages

2. **Verify Requirements**
   - Python 3.8+
   - All packages installed
   - Chrome browser present

3. **Test Basics**
   - Try sample file
   - Process 1-2 records only
   - Disable PDF download

4. **Restart Fresh**
   - Close application
   - Clear browser cache
   - Restart application
   - Try again

---

## Keyboard Shortcuts

- **Ctrl + R**: Refresh current page
- **Ctrl + Click**: Open link in new tab
- **Esc**: Close modal dialogs

---

## Best Practices Summary

1. ✅ Prepare files with correct column names
2. ✅ Process in small batches (50-100 records)
3. ✅ Enable schedule for pending records
4. ✅ Download and archive results regularly
5. ✅ Monitor pending queue
6. ✅ Keep application running for automation
7. ✅ Use PDF download only when needed
8. ✅ Check history for past results

---

## Quick Reference

### File Format
```
Passport No | Name (optional)
AB1234567   | John Doe
```

### Recommended Settings
- **Schedule Interval**: 2 hours
- **Batch Size**: 50-100 records
- **PDF Download**: Only when needed

### Important Folders
- `uploads/`: Uploaded files
- `results/`: Processing results
- `data/`: Configuration and history

---

**Need More Help?**  
Click the **?** button in the application for quick guidelines!

---

*Last Updated: 2024*  
*Version: 2.0*
