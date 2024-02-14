"""
WAFID Medical Status Scraper - Requests Version
Uses requests + BeautifulSoup instead of Selenium
Works on shared hosting without Chrome
"""

import os
import time
import requests
from datetime import datetime
from bs4 import BeautifulSoup
import pandas as pd
import openpyxl
from openpyxl.styles import Alignment, Font, Border, Side
from openpyxl.utils import get_column_letter

class WafidScraper:
    def __init__(self, download_pdf=False, output_dir=None, headless=True):
        self.download_pdf = download_pdf
        self.output_dir = output_dir or os.path.join(os.path.expanduser("~"), "Downloads")
        self.session = requests.Session()
        
        # Enhanced headers to mimic real browser
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
            'Cache-Control': 'max-age=0'
        })
        
        print("Scraper initialized (requests + BeautifulSoup mode)")
        
        # Test connection
        self._test_connection()
    
    def _test_connection(self):
        """Test if we can connect to Wafid website"""
        try:
            print("Testing connection to Wafid...")
            response = self.session.get("https://wafid.com", timeout=10)
            if response.status_code == 200:
                print("Connection test: SUCCESS")
            else:
                print(f"Connection test: WARNING - Status {response.status_code}")
        except Exception as e:
            print(f"Connection test: FAILED - {str(e)}")
            print("WARNING: May not be able to scrape from this server")
    
    def check_single_passport(self, passport_no, nationality_code='135'):
        """Check single passport number and return detailed results"""
        try:
            url = "https://wafid.com/medical-status-search/"
            
            print(f"Checking passport: {passport_no}")
            
            # Step 1: Get the search page
            try:
                response = self.session.get(url, timeout=15)
                response.raise_for_status()
            except requests.exceptions.Timeout:
                print(f"  Timeout error")
                return self._create_error_result(passport_no, "Timeout")
            except requests.exceptions.ConnectionError:
                print(f"  Connection error")
                return self._create_error_result(passport_no, "Connection Error")
            except requests.exceptions.RequestException as e:
                print(f"  Request error: {e}")
                return self._create_error_result(passport_no, "Network Error")
            
            # Step 2: Parse page and extract CSRF token
            soup = BeautifulSoup(response.content, 'html.parser')
            
            csrf_token = None
            csrf_input = soup.find('input', {'name': 'csrfmiddlewaretoken'})
            if csrf_input:
                csrf_token = csrf_input.get('value')
            
            # Step 3: Prepare and submit form
            form_data = {
                'search_variant': '0',
                'passport': passport_no,
                'nationality': nationality_code,
            }
            
            if csrf_token:
                form_data['csrfmiddlewaretoken'] = csrf_token
            
            # Update referer header for form submission
            self.session.headers.update({'Referer': url})
            
            try:
                search_response = self.session.post(
                    url,
                    data=form_data,
                    timeout=15,
                    allow_redirects=True
                )
                search_response.raise_for_status()
            except requests.exceptions.RequestException as e:
                print(f"  Form submission error: {e}")
                return self._create_error_result(passport_no, "Submission Failed")
            
            # Step 4: Parse results
            result_soup = BeautifulSoup(search_response.content, 'html.parser')
            
            # Check for "no record found"
            page_text = result_soup.get_text().lower()
            if any(indicator in page_text for indicator in ['no record found', 'not found', 'no data available']):
                print(f"  No record found")
                return self._create_no_record_result(passport_no)
            
            # Step 5: Extract all data using the actual HTML structure
            extracted_data = self._extract_all_fields(result_soup, passport_no)
            
            # Step 6: Download PDF if requested and status is FIT
            if self.download_pdf and extracted_data.get('Status', '').upper() == 'FIT':
                self._download_pdf(result_soup, passport_no)
            
            print(f"  Status: {extracted_data.get('Status', 'Unknown')}")
            return extracted_data
        
        except Exception as e:
            print(f"  Unexpected error: {e}")
            import traceback
            traceback.print_exc()
            return self._create_error_result(passport_no, "Processing Error")
    
    def _extract_all_fields(self, soup, passport_no):
        """Extract all fields from Wafid result page based on actual HTML structure"""
        data = {
            "Passport No": passport_no,
            "Full Name": "N/A",
            "Nationality": "Pakistani",
            "Gender": "N/A",
            "Marital Status": "N/A",
            "Medical Center": "N/A",
            "Medical Exam Date": "N/A",
            "Status": "Pending"
        }
        
        try:
            # Extract Name from input field with id="name"
            name_input = soup.find('input', {'id': 'name'})
            if name_input and name_input.get('value'):
                data["Full Name"] = name_input.get('value').strip()
            
            # Extract Gender from input field with id="gender"
            gender_input = soup.find('input', {'id': 'gender'})
            if gender_input and gender_input.get('value'):
                gender_value = gender_input.get('value').strip().title()
                data["Gender"] = gender_value
            
            # Extract Marital Status from input field with id="marital_status"
            marital_input = soup.find('input', {'id': 'marital_status'})
            if marital_input and marital_input.get('value'):
                marital_value = marital_input.get('value').strip().title()
                data["Marital Status"] = marital_value
            
            # Extract Medical Center from input field with id="medical_center"
            center_input = soup.find('input', {'id': 'medical_center'})
            if center_input and center_input.get('value'):
                data["Medical Center"] = center_input.get('value').strip()
            
            # Extract Medical Exam Date from input field with id="medical_examination_date"
            exam_date_input = soup.find('input', {'id': 'medical_examination_date'})
            if exam_date_input and exam_date_input.get('value'):
                data["Medical Exam Date"] = exam_date_input.get('value').strip()
            
            # Extract Nationality from input field with id="nationality__name"
            nationality_input = soup.find('input', {'id': 'nationality__name'})
            if nationality_input and nationality_input.get('value'):
                data["Nationality"] = nationality_input.get('value').strip()
            
            # Extract Status from the left floated div with colored span
            # Structure: <div class="left floated"><span style="...color:green...">Fit</span></div>
            status_found = False
            
            # Method 1: Look for left floated div with status
            left_floated_divs = soup.find_all('div', class_='left floated')
            for div in left_floated_divs:
                span = div.find('span', style=lambda x: x and 'color' in str(x))
                if span:
                    status_text = span.get_text(strip=True)
                    # Remove icon text
                    status_text = status_text.replace('check circle outline', '').strip()
                    if status_text:
                        data["Status"] = status_text.upper()
                        status_found = True
                        break
            
            # Method 2: Search for status keywords in page if not found
            if not status_found:
                page_text = soup.get_text()
                if 'UNFIT' in page_text.upper():
                    data["Status"] = 'UNFIT'
                elif 'FIT' in page_text.upper() and 'UNFIT' not in page_text.upper():
                    data["Status"] = 'FIT'
                elif 'PENDING' in page_text.upper():
                    data["Status"] = 'PENDING'
            
        except Exception as e:
            print(f"  Error extracting fields: {e}")
        
        return data
    
    def _download_pdf(self, soup, passport_no):
        """Download PDF certificate"""
        try:
            # Look for PDF download link
            # Structure: <a href="/en/medical-status/xxx/download/" class="ui button large primary">
            pdf_link = soup.find('a', href=lambda x: x and 'download' in str(x) and '.pdf' not in str(x))
            
            if not pdf_link:
                # Alternative: look for any link with "download" text
                pdf_link = soup.find('a', string=lambda x: x and 'pdf' in str(x).lower())
            
            if pdf_link:
                pdf_url = pdf_link.get('href')
                
                # Make URL absolute if relative
                if not pdf_url.startswith('http'):
                    pdf_url = 'https://wafid.com' + pdf_url
                
                # Download the PDF
                pdf_response = self.session.get(pdf_url, timeout=30)
                pdf_response.raise_for_status()
                
                # Save PDF
                pdf_filename = os.path.join(self.output_dir, f"{passport_no}.pdf")
                with open(pdf_filename, 'wb') as f:
                    f.write(pdf_response.content)
                
                print(f"  PDF downloaded: {passport_no}")
                return True
            else:
                print(f"  PDF link not found: {passport_no}")
                return False
        
        except Exception as e:
            print(f"  PDF download error for {passport_no}: {e}")
            return False
    
    def _create_no_record_result(self, passport_no):
        """Create result for no record found"""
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
    
    def _create_error_result(self, passport_no, error_msg):
        """Create result for error"""
        return {
            "Passport No": passport_no,
            "Full Name": f"Error: {error_msg}",
            "Nationality": "Pakistani",
            "Gender": "Error",
            "Marital Status": "Error",
            "Medical Center": "Error",
            "Medical Exam Date": "Error",
            "Status": "Error"
        }
    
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
            
            # Small delay between requests to avoid rate limiting
            time.sleep(2)
        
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
        """Close the session"""
        self.session.close()
        print("Session closed")
