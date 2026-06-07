"""
ResumeIQ - Resume Parser Module
Advanced parsing of resume content to extract structured information
"""

import re
import logging
from typing import Dict, List, Optional, Any
from collections import Counter
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords

from core.utils import TextUtils

logger = logging.getLogger(__name__)

# Ensure NLTK data is available
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

class ResumeParser:
    """Parse and extract structured information from resume text"""
    
    def __init__(self):
        self.text_utils = TextUtils()
        self.stop_words = set(stopwords.words('english'))
        
        # Common resume section headers
        self.section_patterns = {
            'summary': r'(?i)(professional\s+)?(summary|profile|objective|about\s+me)',
            'experience': r'(?i)(work\s+)?(experience|employment|history|background)',
            'education': r'(?i)(education|academic|qualification|university|college)',
            'skills': r'(?i)(technical\s+)?(skills|expertise|competencies|technologies)',
            'projects': r'(?i)(projects|portfolio|work\s+samples)',
            'certifications': r'(?i)(certifications|certificates|licenses|credentials)',
            'achievements': r'(?i)(achievements|awards|honors|accomplishments)',
            'languages': r'(?i)(languages|linguistic\s+skills)',
            'interests': r'(?i)(interests|hobbies|activities)'
        }
    
    def parse(self, text: str) -> Dict[str, Any]:
        """
        Parse resume text and extract all information
        
        Args:
            text: Raw resume text
            
        Returns:
            Dictionary with parsed resume data
        """
        try:
            cleaned_text = self.text_utils.clean_text(text)
            
            parsed_data = {
                'contact_info': self.extract_contact_info(cleaned_text),
                'sections': self.detect_sections(cleaned_text),
                'skills': self.extract_skills(cleaned_text),
                'keywords': self.extract_keywords(cleaned_text),
                'bullet_points': self.extract_bullet_points(cleaned_text),
                'word_count': self.text_utils.count_words(cleaned_text),
                'text': cleaned_text
            }
            
            logger.info(f"Successfully parsed resume: {parsed_data['word_count']} words")
            return parsed_data
            
        except Exception as e:
            logger.error(f"Error parsing resume: {e}")
            return {}
    
    def extract_contact_info(self, text: str) -> Dict[str, Optional[str]]:
        """
        Extract contact information from resume
        
        Args:
            text: Resume text
            
        Returns:
            Dictionary with contact details
        """
        contact_info = {
            'email': self.text_utils.extract_email(text),
            'phone': self.text_utils.extract_phone(text),
            'linkedin': self.text_utils.extract_linkedin(text),
            'github': self.text_utils.extract_github(text),
        }
        
        # Try to extract name (usually first line or near contact info)
        name = self._extract_name(text)
        if name:
            contact_info['name'] = name
        
        return contact_info
    
    def _extract_name(self, text: str) -> Optional[str]:
        """Attempt to extract candidate name from resume"""
        # Simple heuristic: first line that looks like a name
        lines = text.strip().split('\n')
        for line in lines[:5]:  # Check first 5 lines
            line = line.strip()
            # Skip lines with contact info
            if any(symbol in line for symbol in ['@', 'http', 'www', '.com']):
                continue
            # Check if line looks like a name (2-4 words, all capitalized)
            words = line.split()
            if 2 <= len(words) <= 4:
                if all(word[0].isupper() for word in words if word):
                    return line
        return None
    
    def detect_sections(self, text: str) -> Dict[str, str]:
        """
        Detect and extract resume sections
        
        Args:
            text: Resume text
            
        Returns:
            Dictionary mapping section names to their content
        """
        sections = {}
        lines = text.split('\n')
        
        current_section = 'header'
        section_content = []
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # Check if line is a section header
            found_section = None
            for section_name, pattern in self.section_patterns.items():
                if re.match(pattern, line) and len(line.split()) <= 5:
                    found_section = section_name
                    break
            
            if found_section:
                # Save previous section
                if current_section and section_content:
                    sections[current_section] = '\n'.join(section_content)
                
                current_section = found_section
                section_content = []
            else:
                section_content.append(line)
        
        # Save last section
        if current_section and section_content:
            sections[current_section] = '\n'.join(section_content)
        
        return sections
    
    def extract_skills(self, text: str) -> List[str]:
        """
        Extract skills from resume text
        
        Args:
            text: Resume text
            
        Returns:
            List of identified skills
        """
        from data.skills_db import ALL_SKILLS
        
        found_skills = []
        text_lower = text.lower()
        
        for skill in ALL_SKILLS:
            if skill.lower() in text_lower:
                found_skills.append(skill)
        
        return sorted(list(set(found_skills)))
    
    def extract_keywords(self, text: str) -> List[str]:
        """
        Extract important keywords from resume
        
        Args:
            text: Resume text
            
        Returns:
            List of keywords
        """
        # Tokenize and remove stop words
        words = word_tokenize(text.lower())
        words = [w for w in words if w.isalnum() and w not in self.stop_words]
        
        # Get word frequencies
        word_freq = Counter(words)
        
        # Return most common meaningful words (excluding very short ones)
        keywords = [word for word, count in word_freq.most_common(50) 
                   if len(word) > 3 and count > 1]
        
        return keywords
    
    def extract_bullet_points(self, text: str) -> List[str]:
        """
        Extract bullet points from resume
        
        Args:
            text: Resume text
            
        Returns:
            List of bullet point strings
        """
        bullet_points = []
        lines = text.split('\n')
        
        for line in lines:
            line = line.strip()
            # Check for common bullet point markers
            if re.match(r'^[•\-\*\d+\.]\s', line):
                bullet_points.append(line.lstrip('•-*0123456789. '))
        
        return bullet_points
    
    def get_resume_stats(self, parsed_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Calculate resume statistics
        
        Args:
            parsed_data: Parsed resume data
            
        Returns:
            Dictionary of statistics
        """
        stats = {
            'word_count': parsed_data.get('word_count', 0),
            'section_count': len(parsed_data.get('sections', {})),
            'skill_count': len(parsed_data.get('skills', [])),
            'bullet_points_count': len(parsed_data.get('bullet_points', [])),
            'has_email': bool(parsed_data.get('contact_info', {}).get('email')),
            'has_phone': bool(parsed_data.get('contact_info', {}).get('phone')),
            'has_linkedin': bool(parsed_data.get('contact_info', {}).get('linkedin')),
            'has_github': bool(parsed_data.get('contact_info', {}).get('github')),
        }
        return stats