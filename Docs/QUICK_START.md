# Quick Start Guide - Wafid Medical Status Checker

## 🚀 Get Started in 3 Minutes

### Step 1: Install (First Time Only)
```bash
# Run the installation script
install.bat

# Wait for completion
```

### Step 2: Start Application
```bash
# Double-click or run
start.bat

# Application opens at http://localhost:5000
```

### Step 3: Process Your First File

1. **Prepare Your File**
   - Excel or CSV format
   - Must have "Passport No" column
   - Example: See `sample_passport_list.csv`

2. **Upload**
   - Go to "Upload & Process"
   - Drag & drop your file OR click Browse
   - Wait for validation

3. **Process**
   - Choose options (PDF download: Yes/No)
   - Click "Start Processing"
   - Wait for completion (don't close browser)

4. **Download Results**
   - Click "Download Results"
   - Excel file with all data
   - Check results folder for PDFs (if enabled)

### Step 4: Enable Automation (Optional)

1. Go to "Schedule" page
2. Toggle "Enable Automatic Schedule" ON
3. Select interval (default: 2 hours)
4. Click "Save Configuration"

**Done!** Pending records will be rechecked automatically.

---

## 📋 File Format Example

Your Excel/CSV should look like this:

```
Passport No | Name          | Remarks
AB1234567   | John Doe      | Optional
CD9876543   | Jane Smith    | Optional
EF5432109   | Bob Johnson   | Optional
```

**Important**: Only "Passport No" column is required!

---

## 🎯 Common Tasks

### Check Status of Passports
1. Upload file with passport numbers
2. Click "Start Processing"
3. Download results

### Recheck Pending Records
1. Go to Dashboard
2. Click "Process Pending"
3. Wait for completion

### View Past Results
1. Go to "History" page
2. Find your processing run
3. Click download button

### Enable Auto-Checking
1. Go to "Schedule" page
2. Enable schedule
3. Set interval
4. Save

---

## ⚡ Tips for Best Results

✅ **DO:**
- Use correct passport number format
- Process 50-100 records at a time
- Enable schedule for pending records
- Keep app running for automation

❌ **DON'T:**
- Close browser during processing
- Upload files larger than 16MB
- Process same records repeatedly
- Disable schedule if you have pending records

---

## 🆘 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| Upload fails | Check file format (Excel/CSV only) |
| No column found | Rename column to "Passport No" |
| Processing stuck | Wait 2-3 min, check internet |
| Schedule not working | Ensure app is running |
| Chrome error | Install/update Chrome browser |

---

## 📞 Need Help?

1. Click the **?** button in the app
2. Read `USER_GUIDE.md` for detailed instructions
3. Check `README.md` for technical details

---

## 🎉 You're Ready!

Start processing medical status checks now!

**Remember**: Keep the application running for scheduled checks to work.

---

*Version 2.0 | 2024*
