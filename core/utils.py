"""
ResumeIQ - Utility Functions
Helper utilities for text processing, validation, and formatting
"""

import re
import hashlib
import logging
from typing import List, Dict, Any, Optional, Tuple
from datetime import datetime
from pathlib import Path
import json

logger = logging.getLogger(__name__)

class TextUtils:
    """Text processing utilities"""
    
    @staticmethod
    def clean_text(text: str) -> str:
        """
        Clean and normalize text
        
        Args:
            text: Raw text input
            
        Returns:
            Cleaned text
        """
        try:
            # Remove extra whitespace
            text = re.sub(r'\s+', ' ', text)
            # Remove special characters but keep punctuation
            text = re.sub(r'[^\w\s.,!?;:()\[\]{}\-@#&]', '', text)
            # Normalize line endings
            text = text.replace('\r\n', '\n').replace('\r', '\n')
            return text.strip()
        except Exception as e:
            logger.error(f"Error cleaning text: {e}")
            return text
    
    @staticmethod
    def extract_email(text: str) -> Optional[str]:
        """
        Extract email address from text
        
        Args:
            text: Input text
            
        Returns:
            Email address if found, else None
        """
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        matches = re.findall(email_pattern, text)
        return matches[0] if matches else None
    
    @staticmethod
    def extract_phone(text: str) -> Optional[str]:
        """
        Extract phone number from text
        
        Args:
            text: Input text
            
        Returns:
            Phone number if found, else None
        """
        # Match various phone formats
        phone_patterns = [
            r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b',  # 123-456-7890
            r'\b\(\d{3}\)\s*\d{3}[-.]?\d{4}\b',  # (123) 456-7890
            r'\b\+\d{1,3}[-.]?\d{3}[-.]?\d{3}[-.]?\d{4}\b',  # +1-123-456-7890
        ]
        
        for pattern in phone_patterns:
            matches = re.findall(pattern, text)
            if matches:
                return matches[0]
        return None
    
    @staticmethod
    def extract_linkedin(text: str) -> Optional[str]:
        """Extract LinkedIn URL from text"""
        linkedin_pattern = r'linkedin\.com/in/[\w\-]+'
        matches = re.findall(linkedin_pattern, text, re.IGNORECASE)
        return f"https://www.{matches[0]}" if matches else None
    
    @staticmethod
    def extract_github(text: str) -> Optional[str]:
        """Extract GitHub URL from text"""
        github_pattern = r'github\.com/[\w\-]+'
        matches = re.findall(github_pattern, text, re.IGNORECASE)
        return f"https://www.{matches[0]}" if matches else None
    
    @staticmethod
    def count_words(text: str) -> int:
        """Count words in text"""
        return len(text.split())
    
    @staticmethod
    def count_bullet_points(text: str) -> int:
        """Count bullet points in text"""
        bullet_patterns = [r'•', r'\-', r'\*', r'\d+\.']
        count = 0
        for pattern in bullet_patterns:
            count += len(re.findall(pattern, text))
        return count

class FileUtils:
    """File handling utilities"""
    
    @staticmethod
    def validate_file(file_path: Path, max_size_mb: int = 10) -> bool:
        """
        Validate file size and extension
        
        Args:
            file_path: Path to file
            max_size_mb: Maximum file size in MB
            
        Returns:
            True if valid, False otherwise
        """
        try:
            if not file_path.exists():
                return False
            
            file_size_mb = file_path.stat().st_size / (1024 * 1024)
            if file_size_mb > max_size_mb:
                return False
            
            return True
        except Exception as e:
            logger.error(f"File validation error: {e}")
            return False
    
    @staticmethod
    def generate_file_hash(file_content: bytes) -> str:
        """Generate SHA-256 hash for file content"""
        return hashlib.sha256(file_content).hexdigest()

class ValidationUtils:
    """Data validation utilities"""
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    @staticmethod
    def validate_phone(phone: str) -> bool:
        """Validate phone number format"""
        # Remove common separators
        cleaned = re.sub(r'[\s\-\(\)\.]+', '', phone)
        return len(cleaned) >= 10 and cleaned.isdigit()

class LoggingUtils:
    """Logging configuration"""
    
    @staticmethod
    def setup_logging(log_level: str = "INFO") -> None:
        """Configure application logging"""
        logging.basicConfig(
            level=getattr(logging, log_level),
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('logs/resumeiq.log'),
                logging.StreamHandler()
            ]
        )

class DataUtils:
    """Data processing utilities"""
    
    @staticmethod
    def safe_json_loads(data: str, default: Any = None) -> Any:
        """Safely parse JSON string"""
        try:
            return json.loads(data)
        except (json.JSONDecodeError, TypeError):
            return default
    
    @staticmethod
    def truncate_text(text: str, max_length: int = 100) -> str:
        """Truncate text to specified length"""
        if len(text) <= max_length:
            return text
        return text[:max_length-3] + "..."