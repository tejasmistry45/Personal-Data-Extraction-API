import PyPDF2
import re
from typing import Optional
from data_models import PersonalData

class PersonalDataExtractor:
    def __init__(self):
        self.patterns = {
            'full_name': [
                r'(?:Full Name|Name)\s*:?\s*([A-Za-z\s]+?)(?=\n|Email|Mobile)',
                r'Name\s*:?\s*([A-Za-z\s]{2,50})'
            ],
            'email_address': [
                r'(?:Email Address|Email)\s*:?\s*([\w\.-]+@[\w\.-]+\.\w+)',
                r'([\w\.-]+@[\w\.-]+\.\w+)'
            ],
            'mobile_number': [
                r'(?:Mobile Number|Mobile|Phone)\s*:?\s*([\+\d\s\-\(\)]{10,15})',
                r'(\+\d{1,3}[-.\s]?\d{10}|\d{10})'
            ],
            'aadhaar_number': [
                r'(?:Aadhaar Card Number|Aadhaar Number|Aadhaar)\s*:?\s*([\d\s\-]{12,17})',
                r'(\d{4}[\s\-]?\d{4}[\s\-]?\d{4})'
            ],
            'address': [
                r'(?:Address)\s*:?\s*([^,\n]+(,[^,\n]+){2,})',
                r'Address\s*:?\s*(.{10,200}?)(?=\n.*?:|\n\n|\Z)'
            ],
            'date_of_birth': [
                r'(?:Date of Birth|DOB)\s*:?\s*(\d{1,2}[-/]\d{1,2}[-/]\d{4})',
                r'(\d{1,2}[-/]\d{1,2}[-/]\d{4})'
            ],
            'occupation': [
                r'(?:Occupation|Job|Profession)\s*:?\s*([A-Za-z\s]+?)(?=\n|$)',
                r'Occupation\s*:?\s*([A-Za-z\s]{2,30})'
            ]
        }
    
    def extract_text_from_pdf(self, file_path: str) -> str:
        """Extract text content from PDF file"""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
                return text
        except Exception as e:
            raise Exception(f"Error reading PDF: {str(e)}")
    
    def extract_personal_data(self, text: str) -> PersonalData:
        """Extract personal data using regex patterns"""
        extracted_data = {}
        
        for field, patterns in self.patterns.items():
            for pattern in patterns:
                match = re.search(pattern, text, re.IGNORECASE | re.MULTILINE)
                if match:
                    value = match.group(1).strip()
                    # Clean up the extracted value
                    value = self._clean_extracted_value(field, value)
                    extracted_data[field] = value
                    break
        
        return PersonalData(**extracted_data)
    
    def _clean_extracted_value(self, field: str, value: str) -> str:
        """Clean and format extracted values"""
        value = value.strip()
        
        if field == 'email_address':
            return value.lower()
        elif field == 'mobile_number':
            # Normalize phone number format
            return re.sub(r'[\s\-\(\)]', '', value)
        elif field == 'aadhaar_number':
            # Normalize Aadhaar format
            return re.sub(r'[\s\-]', '', value)
        elif field == 'full_name':
            return value.title()
        
        return value

    def process_pdf_file(self, file_path: str) -> PersonalData:
        """Main method to process PDF and extract data"""
        text = self.extract_text_from_pdf(file_path)
        return self.extract_personal_data(text)
