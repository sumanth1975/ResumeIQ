"""
ResumeIQ - Section Detector Module
Detects and analyzes resume sections with advanced pattern matching
"""

import logging
import re
from typing import Dict, List, Any, Optional, Tuple
from collections import defaultdict

from core.utils import TextUtils

logger = logging.getLogger(__name__)

class SectionDetector:
    """Detect and analyze resume sections"""
    
    def __init__(self):
        self.text_utils = TextUtils()
        
        # Comprehensive section patterns with confidence scores
        self.section_patterns = {
            'contact': {
                'patterns': [
                    r'(?i)(contact\s+information|personal\s+details|contact\s+details)',
                    r'(?i)^\s*(email|phone|address|linkedin|github)',
                ],
                'confidence': 0.9
            },
            'summary': {
                'patterns': [
                    r'(?i)(professional\s+)?(summary|profile|objective|about\s+me|personal\s+statement)',
                    r'(?i)(career\s+objective|executive\s+summary|professional\s+profile)',
                ],
                'confidence': 0.85
            },
            'experience': {
                'patterns': [
                    r'(?i)(work\s+)?(experience|employment|history|background)',
                    r'(?i)(professional\s+experience|work\s+history|career\s+history)',
                    r'(?i)(relevant\s+experience|industry\s+experience)',
                ],
                'confidence': 0.95
            },
            'education': {
                'patterns': [
                    r'(?i)(education|academic|qualification|university|college)',
                    r'(?i)(academic\s+background|educational\s+background|academic\s+history)',
                    r'(?i)(degrees?|diplomas?|coursework)',
                ],
                'confidence': 0.95
            },
            'skills': {
                'patterns': [
                    r'(?i)(technical\s+)?(skills|expertise|competencies|technologies)',
                    r'(?i)(core\s+competencies|key\s+skills|technical\s+skills)',
                    r'(?i)(tools\s+&?\s+technologies|software\s+skills)',
                ],
                'confidence': 0.9
            },
            'projects': {
                'patterns': [
                    r'(?i)(projects|portfolio|work\s+samples|personal\s+projects)',
                    r'(?i)(academic\s+projects|professional\s+projects|side\s+projects)',
                    r'(?i)(open\s+source|github\s+projects)',
                ],
                'confidence': 0.8
            },
            'certifications': {
                'patterns': [
                    r'(?i)(certifications?|certificates?|licenses?|credentials?)',
                    r'(?i)(professional\s+certifications?|industry\s+certifications?)',
                ],
                'confidence': 0.9
            },
            'achievements': {
                'patterns': [
                    r'(?i)(achievements?|awards?|honors?|accomplishments?)',
                    r'(?i)(recognition|distinctions|scholarships?)',
                ],
                'confidence': 0.85
            },
            'languages': {
                'patterns': [
                    r'(?i)(languages?|linguistic\s+skills?|language\s+proficiency)',
                    r'(?i)(foreign\s+languages?|spoken\s+languages?)',
                ],
                'confidence': 0.85
            },
            'publications': {
                'patterns': [
                    r'(?i)(publications?|papers?|research|articles?)',
                    r'(?i)(published\s+work|academic\s+publications?)',
                ],
                'confidence': 0.8
            },
            'volunteer': {
                'patterns': [
                    r'(?i)(volunteer|community\s+service|voluntary\s+work)',
                    r'(?i)(social\s+work|ngo\s+experience|volunteering)',
                ],
                'confidence': 0.75
            },
            'interests': {
                'patterns': [
                    r'(?i)(interests?|hobbies?|activities?)',
                    r'(?i)(personal\s+interests?|extracurricular)',
                ],
                'confidence': 0.7
            },
            'references': {
                'patterns': [
                    r'(?i)(references?|referees?)',
                ],
                'confidence': 0.9
            }
        }
    
    def detect_sections(self, text: str) -> Dict[str, Dict[str, Any]]:
        """
        Detect all sections in resume text
        
        Args:
            text: Resume text content
            
        Returns:
            Dictionary with section information including content and metadata
        """
        try:
            cleaned_text = self.text_utils.clean_text(text)
            lines = cleaned_text.split('\n')
            
            sections = {}
            current_section = 'header'
            current_content = []
            section_boundaries = []
            
            # First pass: detect section boundaries
            for line_num, line in enumerate(lines):
                line = line.strip()
                if not line:
                    continue
                
                detected_section = self._detect_section_header(line)
                
                if detected_section:
                    # Save previous section
                    if current_content:
                        sections[current_section] = {
                            'content': '\n'.join(current_content),
                            'line_start': section_boundaries[-1][1] if section_boundaries else 0,
                            'line_end': line_num - 1
                        }
                    
                    current_section = detected_section
                    current_content = []
                    section_boundaries.append((detected_section, line_num))
                else:
                    current_content.append(line)
            
            # Save last section
            if current_content:
                sections[current_section] = {
                    'content': '\n'.join(current_content),
                    'line_start': section_boundaries[-1][1] if section_boundaries else 0,
                    'line_end': len(lines) - 1
                }
            
            # Second pass: extract metadata for each section
            for section_name in sections:
                sections[section_name]['metadata'] = self._analyze_section_metadata(
                    section_name, sections[section_name]['content']
                )
            
            logger.info(f"Detected {len(sections)} sections: {list(sections.keys())}")
            return sections
            
        except Exception as e:
            logger.error(f"Error detecting sections: {e}")
            return {}
    
    def _detect_section_header(self, line: str) -> Optional[str]:
        """
        Detect if a line is a section header
        
        Args:
            line: Single line of text
            
        Returns:
            Section name if detected, None otherwise
        """
        line = line.strip()
        
        # Skip if line is too long to be a header
        if len(line.split()) > 6:
            return None
        
        # Skip if line contains common non-header patterns
        if re.match(r'^[\d\s,.]+$', line):
            return None
        
        best_match = None
        best_confidence = 0
        
        for section_name, section_info in self.section_patterns.items():
            for pattern in section_info['patterns']:
                if re.match(pattern, line):
                    confidence = section_info['confidence']
                    
                    # Boost confidence for all-caps headers
                    if line.isupper():
                        confidence += 0.05
                    
                    # Boost confidence for lines with colons
                    if ':' in line:
                        confidence += 0.03
                    
                    if confidence > best_confidence:
                        best_confidence = confidence
                        best_match = section_name
        
        return best_match if best_confidence >= 0.7 else None
    
    def _analyze_section_metadata(self, section_name: str, content: str) -> Dict[str, Any]:
        """
        Analyze metadata for a specific section
        
        Args:
            section_name: Name of the section
            content: Section content
            
        Returns:
            Dictionary with section metadata
        """
        metadata = {
            'word_count': self.text_utils.count_words(content),
            'bullet_points': self.text_utils.count_bullet_points(content),
            'has_metrics': bool(re.search(r'\d+%|\$\d+|\d+\s*(million|thousand)', content)),
            'has_dates': bool(re.search(r'\d{4}', content)),
            'line_count': len(content.split('\n')),
        }
        
        # Section-specific analysis
        if section_name == 'experience':
            metadata['job_count'] = self._count_jobs(content)
            metadata['has_bullet_points'] = metadata['bullet_points'] > 0
        
        elif section_name == 'education':
            metadata['has_gpa'] = bool(re.search(r'(?i)gpa\s*[:\s]*\d+\.?\d*', content))
            metadata['has_degree'] = bool(re.search(
                r'(?i)(bachelor|master|phd|doctorate|associate|b\.?s\.?|m\.?s\.?|b\.?a\.?|m\.?b\.?a\.?)', 
                content
            ))
        
        elif section_name == 'skills':
            metadata['skill_count'] = len([s for s in content.split() if len(s) > 1])
            metadata['has_categories'] = bool(re.search(r'(?i)(technical|soft|languages|tools)', content))
        
        return metadata
    
    def _count_jobs(self, content: str) -> int:
        """
        Count number of jobs in experience section
        
        Args:
            content: Experience section content
            
        Returns:
            Estimated number of jobs
        """
        # Count job titles (lines that might be job titles)
        lines = content.split('\n')
        job_indicators = 0
        
        for line in lines:
            line = line.strip()
            # Check for date patterns (common in job entries)
            if re.search(r'\d{4}\s*[-–—to]+\s*(\d{4}|present|current)', line, re.IGNORECASE):
                job_indicators += 1
            # Check for company names (often on separate lines)
            elif re.search(r'(?i)(inc\.?|corp\.?|llc\.?|ltd\.?|limited|corporation)', line):
                job_indicators += 1
        
        return max(1, job_indicators)
    
    def get_section_scores(self, sections: Dict[str, Dict[str, Any]]) -> Dict[str, float]:
        """
        Score each section based on completeness and quality
        
        Args:
            sections: Detected sections with metadata
            
        Returns:
            Dictionary with section quality scores
        """
        scores = {}
        
        required_sections = ['experience', 'education', 'skills']
        optional_sections = ['summary', 'projects', 'certifications', 'achievements']
        
        for section_name in required_sections + optional_sections:
            if section_name in sections:
                metadata = sections[section_name]['metadata']
                score = self._calculate_section_score(section_name, metadata)
                scores[section_name] = score
            elif section_name in required_sections:
                scores[section_name] = 0  # Missing required section
        
        return scores
    
    def _calculate_section_score(self, section_name: str, metadata: Dict[str, Any]) -> float:
        """
        Calculate quality score for a section
        
        Args:
            section_name: Section name
            metadata: Section metadata
            
        Returns:
            Quality score (0-100)
        """
        score = 0
        
        # Word count scoring
        word_count = metadata.get('word_count', 0)
        if section_name == 'experience':
            if word_count >= 150:
                score += 40
            elif word_count >= 100:
                score += 30
            elif word_count >= 50:
                score += 20
        elif section_name == 'summary':
            if 30 <= word_count <= 100:
                score += 40
            elif word_count >= 20:
                score += 30
        else:
            if word_count >= 30:
                score += 40
            elif word_count >= 15:
                score += 30
        
        # Bullet points scoring
        bullet_points = metadata.get('bullet_points', 0)
        if section_name in ['experience', 'achievements']:
            if bullet_points >= 10:
                score += 30
            elif bullet_points >= 5:
                score += 20
            elif bullet_points >= 3:
                score += 10
        
        # Metrics scoring (for experience)
        if section_name == 'experience' and metadata.get('has_metrics'):
            score += 20
        
        # Additional checks
        if metadata.get('has_dates'):
            score += 10
        
        return min(100, score)
    
    def extract_section_content(self, sections: Dict[str, Dict[str, Any]], 
                                section_name: str) -> Optional[str]:
        """
        Extract content for a specific section
        
        Args:
            sections: All detected sections
            section_name: Name of section to extract
            
        Returns:
            Section content or None if not found
        """
        if section_name in sections:
            return sections[section_name].get('content')
        return None
    
    def get_section_order(self, sections: Dict[str, Dict[str, Any]]) -> List[str]:
        """
        Get sections in order of appearance
        
        Args:
            sections: Detected sections
            
        Returns:
            Ordered list of section names
        """
        # Sort sections by their starting line number
        ordered = sorted(
            sections.items(),
            key=lambda x: x[1].get('line_start', 0)
        )
        return [section_name for section_name, _ in ordered]
    
    def validate_section_order(self, sections: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
        """
        Validate if sections are in optimal order
        
        Args:
            sections: Detected sections
            
        Returns:
            Validation results with suggestions
        """
        optimal_order = [
            'summary', 'experience', 'education', 'skills',
            'projects', 'certifications', 'achievements',
            'languages', 'publications', 'volunteer', 'interests'
        ]
        
        current_order = self.get_section_order(sections)
        
        # Check if required sections are present
        required = ['experience', 'education']
        missing_required = [s for s in required if s not in sections]
        
        # Check order issues
        order_issues = []
        for i, section in enumerate(current_order):
            if section in optimal_order:
                optimal_idx = optimal_order.index(section)
                # Check if any later section should come before this one
                for later_section in current_order[i+1:]:
                    if later_section in optimal_order:
                        later_optimal_idx = optimal_order.index(later_section)
                        if later_optimal_idx < optimal_idx:
                            order_issues.append(
                                f"'{later_section}' should come before '{section}'"
                            )
        
        return {
            'current_order': current_order,
            'optimal_order': optimal_order[:len(current_order)],
            'missing_required': missing_required,
            'order_issues': order_issues,
            'is_valid': len(missing_required) == 0 and len(order_issues) == 0
        }
    
    def get_section_statistics(self, sections: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
        """
        Get comprehensive statistics about all sections
        
        Args:
            sections: Detected sections
            
        Returns:
            Statistics dictionary
        """
        total_words = sum(
            section['metadata'].get('word_count', 0) 
            for section in sections.values()
        )
        
        total_bullets = sum(
            section['metadata'].get('bullet_points', 0) 
            for section in sections.values()
        )
        
        return {
            'total_sections': len(sections),
            'total_words': total_words,
            'total_bullets': total_bullets,
            'section_names': list(sections.keys()),
            'has_summary': 'summary' in sections,
            'has_experience': 'experience' in sections,
            'has_education': 'education' in sections,
            'has_skills': 'skills' in sections,
            'has_projects': 'projects' in sections,
            'has_certifications': 'certifications' in sections,
            'has_achievements': 'achievements' in sections,
        }