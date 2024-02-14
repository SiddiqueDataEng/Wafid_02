import os
import time
from datetime import datetime
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
import openpyxl
from openpyxl.styles import Alignment, Font, Border, Side
from openpyxl.utils import get_column_letter

# Sound notifications disabled for server compatibility
SOUND_AVAILABLE = False

class WafidScraper:
    def __init__(self, download_pdf=False, output_dir=None, headless=True):
        self.download_pdf = download_pdf
        self.output_dir = output_dir or os.path.join(os.path.expanduser("~"), "Downloads")
        self.driver = None
        self.wait = None
        self.headless = headless
        self._setup_driver()
    
    def _setup_driver(self):
        """Initialize Chrome WebDriver with options"""
        options = webdriver.ChromeOptions()
        
        if self.headless:
            options.add_argument('--headless')
            options.add_argument('--disable-gpu')
        
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--window-size=1920,1080')
        
        prefs = {
            "download.default_directory": self.output_dir,
            "plugins.always_open_pdf_externally": True,
            "download.prompt_for_download": False
        }
        options.add_experimental_option("prefs", prefs)
        
        try:
            self.driver = webdriver.Chrome(
                service=Service(ChromeDriverManager().install()),
                options=options
            )
            self.wait = WebDriverWait(self.driver, 10)
        except Exception as e:
            error_msg = str(e)
            # Check if it's a Chrome not found error
            if "chrome" in error_msg.lower() or "'NoneType' object has no attribute 'split'" in error_msg:
                raise Exception(
                    "ERROR: Chrome browser is NOT installed on this server.\n\n"
                    "This application requires Chrome/Chromium to scrape the Wafid website.\n\n"
                    "SOLUTION:\n"
                    "1. Run the scraper on your LOCAL Windows machine (where Chrome is installed)\n"
                    "2. Use the web interface only for file management\n"
                    "3. Upload results back to the server\n\n"
                    "See RUN_SCRAPER_LOCALLY.md for instructions."
                )
            else:
                raise Exception(f"Failed to initialize Chrome WebDriver: {error_msg}")
    
    def check_single_passport(self, passport_no, nationality_code='135'):
        """Check single passport number and return detailed results"""
        try:
            self.driver.get("https://wafid.com/medical-status-search/")
            time.sleep(2)
            
            # Click passport radio button
            checkbox = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//*[@id="id_search_variant_0"]'))
            )
            checkbox.click()
            
            # Enter passport number
            passport_input = self.wait.until(
                EC.presence_of_element_located((By.XPATH, '//*[@id="id_passport"]'))
            )
            passport_input.clear()
            passport_input.send_keys(passport_no)
            
            # Select nationality (default: Pakistan - 135)
            nationality_dropdown = self.wait.until(
                EC.presence_of_element_located((By.XPATH, '//*[@id="id_nationality"]'))
            )
            nationality_dropdown.click()
            nationality_option = nationality_dropdown.find_element(
                By.XPATH, f"//option[@value='{nationality_code}']"
            )
            nationality_option.click()
            
            # Click check button
            check_button = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//*[@id="med-status-form-submit"]'))
            )
            check_button.click()
            
            # Wait for results
            time.sleep(3)
            
            # Extract detailed data
            try:
                WebDriverWait(self.driver, 5).until(
                    EC.presence_of_element_located((By.XPATH, '//*[@id="name"]'))
                )
                
                extracted_data = {
                    "Passport No": passport_no,
                    "Full Name": self._safe_get_value('//*[@id="name"]'),
                    "Nationality": "Pakistani",
                    "Gender": self._safe_get_value('//*[@id="gender"]'),
                    "Marital Status": self._safe_get_value('//*[@id="marital_status"]'),
                    "Medical Center": self._safe_get_value('//*[@id="medical_center"]'),
                    "Medical Exam Date": self._safe_get_value('//*[@id="medical_examination_date"]'),
                    "Status": "Pending"
                }
                
                # Extract status
                try:
                    status_div = self.driver.find_element(
                        By.XPATH, "//div[@class='left floated']/span"
                    )
                    status_text = status_div.text.strip().upper()
                    extracted_data["Status"] = status_text
                    
                    # Download PDF if requested and status is FIT (not UNFIT)
                    if self.download_pdf and "FIT" in status_text and "UNFIT" not in status_text:
                        self._download_pdf(passport_no)
                
                except NoSuchElementException:
                    pass
                
                print(f"Processed: {passport_no} - {extracted_data['Status']}")
                return extracted_data
            
            except TimeoutException:
                print(f"No record found: {passport_no}")
                return {
                    "Passport No": passport_no,
                    "Full Name": "No Record",
                    "Nationality": "Pakistani",
                    "Gender": "No Record",
                    "Marital Status": "No Record",
                    "Medical Center": "No Record",
                    "Medical Exam Date": "No Record",
                    "Status": "No Record"
                }
        
        except Exception as e:
            print(f"Error processing {passport_no}: {e}")
            return {
                "Passport No": passport_no,
                "Full Name": "Error",
                "Nationality": "Pakistani",
                "Gender": "Error",
                "Marital Status": "Error",
                "Medical Center": "Error",
                "Medical Exam Date": "Error",
                "Status": "Error"
            }
    
    def _safe_get_value(self, xpath):
        """Safely get element value"""
        try:
            element = self.driver.find_element(By.XPATH, xpath)
            return element.get_attribute("value") or element.text or "N/A"
        except:
            return "N/A"
    
    def _download_pdf(self, passport_no):
        """Download PDF for a passport"""
        try:
            # Try multiple methods to find and click PDF button
            
            # Method 1: Look for PDF link with href containing "download"
            try:
                pdf_link = WebDriverWait(self.driver, 3).until(
                    EC.presence_of_element_located((
                        By.XPATH,
                        "//a[contains(@href, 'download') and contains(., 'PDF')]"
                    ))
                )
                pdf_url = pdf_link.get_attribute('href')
                
                # Download using requests
                import requests
                response = requests.get(pdf_url, timeout=30)
                if response.status_code == 200:
                    pdf_path = os.path.join(self.output_dir, f"{passport_no}.pdf")
                    with open(pdf_path, 'wb') as f:
                        f.write(response.content)
                    print(f"  PDF downloaded: {passport_no}")
                    return True
            except:
                pass
            
            # Method 2: Look for button with onclick
            try:
                pdf_button = self.driver.find_element(
                    By.XPATH,
                    "//a[contains(@onclick, 'window.open') or contains(@class, 'pdf')]"
                )
                pdf_button.click()
                time.sleep(3)
                
                # Check if PDF was downloaded
                for file in os.listdir(self.output_dir):
                    if file.endswith(".pdf") and passport_no in file:
                        print(f"  PDF downloaded: {passport_no}")
                        return True
            except:
                pass
            
            # Method 3: Look for any link with "PDF" text
            try:
                pdf_links = self.driver.find_elements(By.XPATH, "//a[contains(text(), 'PDF')]")
                if pdf_links:
                    pdf_links[0].click()
                    time.sleep(3)
                    
                    # Check downloads folder
                    for file in os.listdir(self.output_dir):
                        if file.endswith(".pdf"):
                            # Rename to passport number
                            old_path = os.path.join(self.output_dir, file)
                            new_path = os.path.join(self.output_dir, f"{passport_no}.pdf")
                            os.rename(old_path, new_path)
                            print(f"  PDF downloaded: {passport_no}")
                            return True
            except:
                pass
            
            print(f"  PDF button not found: {passport_no}")
            return False
        
        except Exception as e:
            print(f"  PDF download error for {passport_no}: {str(e)[:100]}")
            return False
    
    def process_records(self, df, passport_column):
        """Process multiple records from DataFrame"""
        results = []
        pending = []
        
        total = len(df)
        print(f"\n{'='*60}")
        print(f"Processing {total} records...")
        print(f"{'='*60}\n")
        
        for idx, row in df.iterrows():
            passport_no = str(row[passport_column]).strip()
            
            print(f"[{idx+1}/{total}] Checking: {passport_no}")
            
            result = self.check_single_passport(passport_no)
            results.append(result)
            
            # Track pending records (no record found)
            if result['Status'] == 'No Record':
                pending.append({
                    'passport_no': passport_no,
                    'added_date': datetime.now().isoformat()
                })
            
            # Small delay between requests
            time.sleep(1)
        
        print(f"\n{'='*60}")
        print(f"Processing complete!")
        print(f"Total: {total} | Successful: {total - len(pending)} | Pending: {len(pending)}")
        print(f"{'='*60}\n")
        
        return results, pending
    
    def save_to_excel(self, data, output_dir):
        """Save results to formatted Excel file"""
        timestamp = datetime.now().strftime("%d-%m-%Y_%H-%M-%S")
        filename = os.path.join(output_dir, f"Medical_Status_{timestamp}.xlsx")
        
        headers = [
            "Passport No", "Full Name", "Nationality", "Gender", "Marital Status",
            "Medical Center", "Medical Exam Date", "Status"
        ]
        
        df = pd.DataFrame(data, columns=headers)
        df.to_excel(filename, index=False, startrow=1, header=True)
        
        # Apply formatting
        wb = openpyxl.load_workbook(filename)
        ws = wb.active
        
        # Add title
        title = f"Wafid Medical Status Report - {datetime.now().strftime('%d-%b-%Y %H:%M:%S')}"
        ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(headers))
        ws.cell(row=1, column=1).value = title
        ws.cell(row=1, column=1).alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(row=1, column=1).font = Font(bold=True, size=14, color="FFFFFF")
        ws.cell(row=1, column=1).fill = openpyxl.styles.PatternFill(
            start_color="4472C4", end_color="4472C4", fill_type="solid"
        )
        
        # Add Sr# column
        ws.insert_cols(1)
        ws.cell(row=2, column=1, value="Sr#")
        ws.cell(row=2, column=1).font = Font(bold=True)
        
        for i in range(len(data)):
            ws.cell(row=i + 3, column=1, value=i + 1)
        
        # Format headers
        for col in range(1, len(headers) + 2):
            cell = ws.cell(row=2, column=col)
            cell.font = Font(bold=True)
            cell.fill = openpyxl.styles.PatternFill(
                start_color="D9E1F2", end_color="D9E1F2", fill_type="solid"
            )
        
        # Apply borders
        thin_border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
        
        for row in ws.iter_rows(min_row=1, max_row=ws.max_row, min_col=1, max_col=ws.max_column):
            for cell in row:
                cell.border = thin_border
                cell.alignment = Alignment(vertical="center", wrap_text=True)
        
        # Auto-adjust column widths
        for col in ws.columns:
            max_length = 0
            col_letter = get_column_letter(col[0].column)
            for cell in col:
                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))
            ws.column_dimensions[col_letter].width = min(max_length + 3, 50)
        
        wb.save(filename)
        wb.close()
        
        print(f"Results saved: {filename}")
        return filename
    
    def close(self):
        """Close the WebDriver"""
        if self.driver:
            self.driver.quit()
            print("WebDriver closed")
