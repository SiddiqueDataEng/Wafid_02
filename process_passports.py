#!/usr/bin/env python3
"""
WAFID Medical Status Checker - Local Processing Script

This script processes passport numbers locally on your Windows machine.
Use this when Chrome is not available on the cPanel server.

Usage:
    python process_passports.py                    # Interactive mode
    python process_passports.py passports.csv      # With file argument
"""

import sys
import os
import pandas as pd
from wafid_scraper import WafidScraper
from datetime import datetime

def print_banner():
    """Print welcome banner"""
    print("\n" + "="*60)
    print("  WAFID MEDICAL STATUS CHECKER - LOCAL PROCESSOR")
    print("="*60 + "\n")

def get_input_file():
    """Get input file from user"""
    if len(sys.argv) > 1:
        return sys.argv[1]
    
    print("📂 Enter the path to your passport list file:")
    print("   Supported formats: CSV, TXT, Excel (XLSX/XLS)")
    print()
    return input("   File path: ").strip().strip('"')

def read_passport_file(input_file):
    """Read passport numbers from file"""
    print(f"\n📂 Reading file: {input_file}")
    
    if not os.path.exists(input_file):
        raise FileNotFoundError(f"File not found: {input_file}")
    
    # Read based on file extension
    if input_file.endswith('.txt'):
        # Text file - one passport per line
        with open(input_file, 'r') as f:
            lines = [line.strip() for line in f if line.strip()]
        df = pd.DataFrame(lines, columns=['PP#'])
        passport_col = 'PP#'
    
    elif input_file.endswith('.csv'):
        # CSV file
        df = pd.read_csv(input_file)
        # Auto-detect passport column
        passport_col = next(
            (col for col in df.columns 
             if any(keyword in col.lower() for keyword in 
                   ['passport', 'pp#', 'pp', 'ppno', 'pp no'])),
            df.columns[0]
        )
    
    else:
        # Excel file
        df = pd.read_excel(input_file)
        passport_col = next(
            (col for col in df.columns 
             if any(keyword in col.lower() for keyword in 
                   ['passport', 'pp#', 'pp', 'ppno', 'pp no'])),
            df.columns[0]
        )
    
    return df, passport_col

def get_user_options():
    """Get processing options from user"""
    print("\n⚙️  Processing Options:")
    print()
    
    # PDF download option
    pdf_input = input("   Download PDFs for FIT/UNFIT results? (y/n) [n]: ").lower()
    download_pdf = pdf_input == 'y'
    
    # Headless mode option
    headless_input = input("   Run in headless mode (no browser window)? (y/n) [n]: ").lower()
    headless = headless_input == 'y'
    
    return download_pdf, headless

def main():
    """Main processing function"""
    try:
        print_banner()
        
        # Get input file
        input_file = get_input_file()
        
        # Read passport numbers
        df, passport_col = read_passport_file(input_file)
        
        print(f"✅ Found {len(df)} passport numbers")
        print(f"📋 Using column: {passport_col}")
        
        # Show first few passport numbers
        print(f"\n📝 First few passport numbers:")
        for i, passport in enumerate(df[passport_col].head(5), 1):
            print(f"   {i}. {passport}")
        if len(df) > 5:
            print(f"   ... and {len(df) - 5} more")
        
        # Get processing options
        download_pdf, headless = get_user_options()
        
        # Confirm before processing
        print(f"\n⚠️  Ready to process {len(df)} passport numbers")
        confirm = input("   Continue? (y/n) [y]: ").lower()
        if confirm == 'n':
            print("\n❌ Cancelled by user")
            return
        
        # Create output directory
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_dir = f"results/Medical_Status_{timestamp}"
        os.makedirs(output_dir, exist_ok=True)
        
        print(f"\n🚀 Starting scraper...")
        print(f"📁 Results will be saved to: {output_dir}")
        print(f"⏱️  Estimated time: {len(df) * 7} seconds (~7 sec per passport)")
        print()
        
        # Initialize scraper
        scraper = WafidScraper(
            download_pdf=download_pdf,
            output_dir=output_dir,
            headless=headless
        )
        
        # Process records
        results, pending = scraper.process_records(df, passport_col)
        
        # Save results
        excel_file = scraper.save_to_excel(results, output_dir)
        
        # Close browser
        scraper.close()
        
        # Print summary
        print(f"\n{'='*60}")
        print(f"✅ PROCESSING COMPLETE!")
        print(f"{'='*60}")
        print(f"📊 Total Records:     {len(results)}")
        print(f"✅ Successful:        {len(results) - len(pending)}")
        print(f"⏳ Pending:           {len(pending)}")
        print(f"📄 Results File:      {excel_file}")
        print(f"📁 Output Directory:  {output_dir}")
        print(f"{'='*60}\n")
        
        if pending:
            print(f"⚠️  {len(pending)} records are pending (no record found)")
            print(f"   These will need to be rechecked later.\n")
        
        # Next steps
        print("📤 Next Steps:")
        print("   1. Open the Excel file to view results")
        print("   2. Upload results to cPanel:")
        print(f"      → ~/public_html/wafid/results/")
        print("   3. View in web interface:")
        print("      → https://services.sattioes.com.pk/wafid/history")
        print()
        
        # Open results folder
        open_folder = input("📂 Open results folder now? (y/n) [y]: ").lower()
        if open_folder != 'n':
            os.startfile(output_dir)
    
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrupted by user")
        print("   Processing stopped. Partial results may be available.\n")
    
    except FileNotFoundError as e:
        print(f"\n❌ Error: {e}")
        print("   Please check the file path and try again.\n")
    
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n📋 Troubleshooting:")
        print("   1. Make sure Chrome browser is installed")
        print("   2. Check your internet connection")
        print("   3. Verify the input file format")
        print("   4. Run: pip install -r requirements.txt")
        print()
        
        # Show full traceback for debugging
        import traceback
        print("🔍 Full error details:")
        traceback.print_exc()
        print()

if __name__ == '__main__':
    main()
    input("\nPress Enter to exit...")
