"""
ResumeIQ - Text Extraction Module
Extracts text from PDF and DOCX resume files
"""

import logging
from pathlib import Path
from typing import Tuple, Optional
import fitz  # PyMuPDF
from docx import Document

logger = logging.getLogger(__name__)

class TextExtractor:
    """Extract text from various file formats"""
    
    SUPPORTED_FORMATS = {'.pdf': 'PDF', '.docx': 'DOCX'}
    
    def __init__(self):
        self.errors = []
    
    def extract(self, file_path: Path) -> Tuple[Optional[str], Optional[str]]:
        """
        Extract text from file based on extension
        
        Args:
            file_path: Path to the resume file
            
        Returns:
            Tuple of (extracted_text, error_message)
        """
        try:
            extension = file_path.suffix.lower()
            
            if extension not in self.SUPPORTED_FORMATS:
                error_msg = f"Unsupported file format: {extension}. Supported formats: {', '.join(self.SUPPORTED_FORMATS.keys())}"
                logger.error(error_msg)
                return None, error_msg
            
            if extension == '.pdf':
                return self._extract_from_pdf(file_path)
            elif extension == '.docx':
                return self._extract_from_docx(file_path)
                
        except Exception as e:
            error_msg = f"Text extraction failed: {str(e)}"
            logger.error(error_msg)
            return None, error_msg
    
    def _extract_from_pdf(self, file_path: Path) -> Tuple[Optional[str], Optional[str]]:
        """
        Extract text from PDF using PyMuPDF
        
        Args:
            file_path: Path to PDF file
            
        Returns:
            Tuple of (extracted_text, error_message)
        """
        try:
            doc = fitz.open(str(file_path))
            text_parts = []
            
            for page_num, page in enumerate(doc, 1):
                try:
                    page_text = page.get_text()
                    if page_text.strip():
                        text_parts.append(f"--- Page {page_num} ---\n{page_text}")
                except Exception as e:
                    logger.warning(f"Error extracting text from page {page_num}: {e}")
                    continue
            
            doc.close()
            
            if not text_parts:
                return None, "No text content found in PDF file"
            
            full_text = "\n\n".join(text_parts)
            logger.info(f"Successfully extracted {len(full_text)} characters from PDF")
            return full_text, None
            
        except fitz.FileDataError:
            error_msg = "Invalid or corrupted PDF file"
            logger.error(error_msg)
            return None, error_msg
        except Exception as e:
            error_msg = f"PDF extraction error: {str(e)}"
            logger.error(error_msg)
            return None, error_msg
    
    def _extract_from_docx(self, file_path: Path) -> Tuple[Optional[str], Optional[str]]:
        """
        Extract text from DOCX using python-docx
        
        Args:
            file_path: Path to DOCX file
            
        Returns:
            Tuple of (extracted_text, error_message)
        """
        try:
            doc = Document(str(file_path))
            text_parts = []
            
            # Extract text from paragraphs
            for para in doc.paragraphs:
                if para.text.strip():
                    text_parts.append(para.text)
            
            # Extract text from tables
            for table in doc.tables:
                for row in table.rows:
                    row_text = []
                    for cell in row.cells:
                        if cell.text.strip():
                            row_text.append(cell.text.strip())
                    if row_text:
                        text_parts.append(" | ".join(row_text))
            
            if not text_parts:
                return None, "No text content found in DOCX file"
            
            full_text = "\n".join(text_parts)
            logger.info(f"Successfully extracted {len(full_text)} characters from DOCX")
            return full_text, None
            
        except Exception as e:
            error_msg = f"DOCX extraction error: {str(e)}"
            logger.error(error_msg)
            return None, error_msg
    
    def extract_metadata(self, file_path: Path) -> dict:
        """
        Extract file metadata
        
        Args:
            file_path: Path to file
            
        Returns:
            Dictionary containing metadata
        """
        metadata = {
            'filename': file_path.name,
            'file_size_kb': round(file_path.stat().st_size / 1024, 2),
            'extension': file_path.suffix.lower(),
            'format': self.SUPPORTED_FORMATS.get(file_path.suffix.lower(), 'Unknown')
        }
        return metadata