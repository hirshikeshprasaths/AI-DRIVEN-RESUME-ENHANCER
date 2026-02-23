import PyPDF2
from docx import Document
import os

class DocumentParser:
    @staticmethod
    def parse_file(file_path):
        """Parse a document and extract text content"""
        file_extension = os.path.splitext(file_path)[1].lower()
        
        if file_extension == '.pdf':
            return DocumentParser._parse_pdf(file_path)
        elif file_extension == '.docx':
            return DocumentParser._parse_docx(file_path)
        elif file_extension == '.txt':
            return DocumentParser._parse_txt(file_path)
        else:
            raise ValueError(f"Unsupported file format: {file_extension}")
    
    @staticmethod
    def _parse_pdf(file_path):
        """Extract text from PDF file"""
        text = ""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
        except Exception as e:
            raise Exception(f"Error parsing PDF: {str(e)}")
        return text.strip()
    
    @staticmethod
    def _parse_docx(file_path):
        """Extract text from DOCX file"""
        try:
            doc = Document(file_path)
            text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
        except Exception as e:
            raise Exception(f"Error parsing DOCX: {str(e)}")
        return text.strip()
    
    @staticmethod
    def _parse_txt(file_path):
        """Extract text from TXT file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                text = file.read()
        except Exception as e:
            raise Exception(f"Error parsing TXT: {str(e)}")
        return text.strip()