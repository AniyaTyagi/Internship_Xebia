import PyPDF2
import pdfplumber
import re
from datetime import datetime

class Resume:
    def __init__(self, file_path):
        self.file_path = file_path
        self.text = ""
        self.email = ""
        self.phone = ""
        self.skills = []
        self.experience_years = 0
        
    def extract_text(self):
        """Extract text from PDF resume"""
        try:
            with pdfplumber.open(self.file_path) as pdf:
                self.text = ""
                for page in pdf.pages:
                    self.text += page.extract_text() + "\n"
            return self.text
        except Exception as e:
            # Fallback to PyPDF2
            try:
                with open(self.file_path, 'rb') as file:
                    pdf_reader = PyPDF2.PdfReader(file)
                    self.text = ""
                    for page in pdf_reader.pages:
                        self.text += page.extract_text() + "\n"
                return self.text
            except Exception as e:
                raise Exception(f"Error extracting text: {str(e)}")
    
    def extract_contact_info(self):
        """Extract email and phone from resume"""
        # Email extraction
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, self.text)
        self.email = emails[0] if emails else ""
        
        # Phone extraction
        phone_pattern = r'[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}'
        phones = re.findall(phone_pattern, self.text)
        self.phone = phones[0] if phones else ""
        
        return {"email": self.email, "phone": self.phone}
    
    def to_dict(self):
        """Convert resume data to dictionary"""
        return {
            "text": self.text,
            "email": self.email,
            "phone": self.phone,
            "skills": self.skills,
            "experience_years": self.experience_years
        }
