"""
ResumeIQ - ATS Scoring Module
Comprehensive ATS (Applicant Tracking System) scoring algorithm
"""

import logging
import re
from typing import Dict, List, Tuple, Any
from dataclasses import dataclass

from core.utils import TextUtils
from config.settings import app_config, model_config
from data.action_verbs import ALL_ACTION_VERBS

logger = logging.getLogger(__name__)

@dataclass
class ATSScore:
    """ATS Score dataclass"""
    overall_score: float
    level: str
    breakdown: Dict[str, float]
    recommendations: List[str]

class ATSScorer:
    """Calculate ATS compatibility score for resumes"""
    
    def __init__(self):
        self.text_utils = TextUtils()
        self.weights = app_config.ATS_WEIGHTS
        self.score_levels = app_config.SCORE_LEVELS
    
    def score_resume(self, text: str) -> ATSScore:
        """
        Calculate ATS score for resume
        
        Args:
            text: Resume text content
            
        Returns:
            ATSScore object with overall score and breakdown
        """
        try:
            cleaned_text = self.text_utils.clean_text(text)
            
            # Calculate individual scores
            contact_score = self._score_contact_info(cleaned_text)
            sections_score = self._score_sections(cleaned_text)
            verbs_score = self._score_action_verbs(cleaned_text)
            achievements_score = self._score_achievements(cleaned_text)
            keyword_score = self._score_keyword_density(cleaned_text)
            formatting_score = self._score_formatting(cleaned_text)
            length_score = self._score_length(cleaned_text)
            
            # Calculate weighted overall score
            overall = (
                contact_score * self.weights['contact_info'] +
                sections_score * self.weights['resume_sections'] +
                verbs_score * self.weights['action_verbs'] +
                achievements_score * self.weights['quantified_achievements'] +
                keyword_score * self.weights['keyword_density'] +
                formatting_score * self.weights['formatting_quality'] +
                length_score * self.weights['resume_length']
            )
            
            overall = min(100, overall)  # Cap at 100
            
            # Determine score level
            level = self._get_score_level(overall)
            
            # Generate recommendations
            recommendations = self._generate_recommendations({
                'contact_info': contact_score,
                'resume_sections': sections_score,
                'action_verbs': verbs_score,
                'quantified_achievements': achievements_score,
                'keyword_density': keyword_score,
                'formatting_quality': formatting_score,
                'resume_length': length_score
            })
            
            logger.info(f"ATS Score calculated: {overall:.1f} ({level})")
            
            return ATSScore(
                overall_score=round(overall, 1),
                level=level,
                breakdown={
                    'Contact Information': round(contact_score, 1),
                    'Resume Sections': round(sections_score, 1),
                    'Action Verbs': round(verbs_score, 1),
                    'Quantified Achievements': round(achievements_score, 1),
                    'Keyword Density': round(keyword_score, 1),
                    'Formatting Quality': round(formatting_score, 1),
                    'Resume Length': round(length_score, 1)
                },
                recommendations=recommendations
            )
            
        except Exception as e:
            logger.error(f"Error calculating ATS score: {e}")
            return ATSScore(
                overall_score=0,
                level="Error",
                breakdown={},
                recommendations=["Error calculating score. Please try again."]
            )
    
    def _score_contact_info(self, text: str) -> float:
        """Score contact information completeness"""
        score = 0
        
        # Check for email
        if self.text_utils.extract_email(text):
            score += 40
        
        # Check for phone
        if self.text_utils.extract_phone(text):
            score += 30
        
        # Check for LinkedIn
        if self.text_utils.extract_linkedin(text):
            score += 15
        
        # Check for GitHub
        if self.text_utils.extract_github(text):
            score += 15
        
        return score
    
    def _score_sections(self, text: str) -> float:
        """Score based on presence of key resume sections"""
        required_sections = ['experience', 'education', 'skills']
        optional_sections = ['summary', 'projects', 'certifications', 'achievements']
        
        text_lower = text.lower()
        section_score = 0
        
        # Required sections (60% of score)
        for section in required_sections:
            if section in text_lower:
                section_score += 20
        
        # Optional sections (40% of score)
        for section in optional_sections:
            if section in text_lower:
                section_score += 10
        
        return min(100, section_score)
    
    def _score_action_verbs(self, text: str) -> float:
        """Score based on usage of strong action verbs"""
        words = text.lower().split()
        verb_count = sum(1 for word in words if word in ALL_ACTION_VERBS)
        
        # Ideal: 15-25 action verbs
        if verb_count >= 20:
            return 100
        elif verb_count >= 15:
            return 85
        elif verb_count >= 10:
            return 70
        elif verb_count >= 5:
            return 50
        else:
            return max(10, verb_count * 10)
    
    def _score_achievements(self, text: str) -> float:
        """Score based on quantified achievements"""
        # Look for numbers and percentages
        quantified_patterns = [
            r'\d+%',  # Percentages
            r'\$\d+',  # Dollar amounts
            r'\d+\s*(million|thousand|billion)',  # Large numbers
            r'increased\s*(by|to)\s*\d+',  # Increase metrics
            r'reduced\s*(by|to)\s*\d+',  # Reduction metrics
            r'managed\s*\d+',  # Management metrics
            r'team\s*of\s*\d+',  # Team size
            r'\d+\s*(years|months)',  # Time periods
        ]
        
        achievement_count = 0
        for pattern in quantified_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            achievement_count += len(matches)
        
        # Score based on number of quantified achievements
        if achievement_count >= 8:
            return 100
        elif achievement_count >= 5:
            return 80
        elif achievement_count >= 3:
            return 60
        elif achievement_count >= 1:
            return 40
        else:
            return 0
    
    def _score_keyword_density(self, text: str) -> float:
        """Score based on keyword optimization"""
        from data.skills_db import ALL_SKILLS
        
        words = text.lower().split()
        total_words = len(words)
        
        if total_words == 0:
            return 0
        
        # Count skill keywords
        skill_count = sum(1 for word in words if word in 
                         [s.lower() for s in ALL_SKILLS])
        
        # Calculate keyword density
        density = (skill_count / total_words) * 100
        
        # Ideal density: 3-5%
        if 3 <= density <= 5:
            return 100
        elif density > 5:
            return 80  # Slightly over-optimized
        elif density >= 2:
            return 60
        else:
            return max(20, density * 20)
    
    def _score_formatting(self, text: str) -> float:
        """Score resume formatting quality"""
        score = 0
        
        # Check for bullet points
        bullet_count = self.text_utils.count_bullet_points(text)
        if bullet_count >= 10:
            score += 30
        elif bullet_count >= 5:
            score += 15
        
        # Check for consistent spacing
        if not re.search(r'\n{3,}', text):  # No excessive blank lines
            score += 20
        
        # Check for section headers (all caps or title case)
        lines = text.split('\n')
        header_count = sum(1 for line in lines 
                          if line.strip() and (
                              line.isupper() or 
                              line.istitle()
                          ) and len(line.split()) <= 5)
        
        if header_count >= 4:
            score += 25
        elif header_count >= 2:
            score += 15
        
        # Check for appropriate length per section
        if len(text.split('\n')) >= 20:
            score += 25
        elif len(text.split('\n')) >= 10:
            score += 15
        
        return min(100, score)
    
    def _score_length(self, text: str) -> float:
        """Score based on resume length"""
        word_count = self.text_utils.count_words(text)
        
        # Optimal: 400-700 words
        if 400 <= word_count <= 700:
            return 100
        elif 300 <= word_count <= 800:
            return 85
        elif 200 <= word_count <= 900:
            return 70
        elif word_count > 900:
            return 50  # Too long
        elif word_count > 100:
            return 40  # Too short
        else:
            return 20
    
    def _get_score_level(self, score: float) -> str:
        """Determine score level category"""
        for level, (min_score, max_score) in self.score_levels.items():
            if min_score <= score <= max_score:
                return level
        return "Unknown"
    
    def _generate_recommendations(self, scores: Dict[str, float]) -> List[str]:
        """Generate improvement recommendations based on scores"""
        recommendations = []
        
        if scores['contact_info'] < 70:
            recommendations.append("📧 Add complete contact information (email, phone, LinkedIn)")
        
        if scores['resume_sections'] < 70:
            recommendations.append("📑 Include key sections: Experience, Education, and Skills")
        
        if scores['action_verbs'] < 70:
            recommendations.append("💪 Use more strong action verbs to describe your experience")
        
        if scores['quantified_achievements'] < 60:
            recommendations.append("📊 Add metrics and numbers to quantify your achievements")
        
        if scores['keyword_density'] < 60:
            recommendations.append("🔑 Include more industry-relevant keywords and skills")
        
        if scores['formatting_quality'] < 70:
            recommendations.append("📐 Improve formatting with consistent bullet points and headers")
        
        if scores['resume_length'] < 70:
            word_count_issue = "too short" if scores['resume_length'] < 50 else "too long"
            recommendations.append(f"📏 Optimize resume length (currently {word_count_issue})")
        
        if not recommendations:
            recommendations.append("✅ Your resume is well-optimized for ATS!")
        
        return recommendations