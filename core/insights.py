"""
ResumeIQ - Insights Generator Module
Generates detailed insights and analysis from resume parsing
"""

import logging
import re
from typing import Dict, List, Any
from collections import Counter

from core.utils import TextUtils
from data.action_verbs import ACTION_VERBS, ALL_ACTION_VERBS
from data.skills_db import ALL_SKILLS, SKILLS_DATABASE

logger = logging.getLogger(__name__)

class InsightsGenerator:
    """Generate comprehensive insights from resume analysis"""
    
    def __init__(self):
        self.text_utils = TextUtils()
    
    def generate_insights(self, parsed_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate all insights from parsed resume data
        
        Args:
            parsed_data: Parsed resume information
            
        Returns:
            Dictionary of insights
        """
        try:
            text = parsed_data.get('text', '')
            
            insights = {
                'experience_estimation': self.estimate_experience(text),
                'action_verb_analysis': self.analyze_action_verbs(text),
                'skill_distribution': self.analyze_skill_distribution(parsed_data.get('skills', [])),
                'section_quality': self.analyze_section_quality(parsed_data.get('sections', {})),
                'readability': self.analyze_readability(text),
                'keyword_optimization': self.analyze_keywords(parsed_data.get('keywords', [])),
                'format_analysis': self.analyze_format(text)
            }
            
            return insights
            
        except Exception as e:
            logger.error(f"Error generating insights: {e}")
            return {}
    
    def estimate_experience(self, text: str) -> Dict[str, Any]:
        """
        Estimate years of experience from resume
        
        Args:
            text: Resume text
            
        Returns:
            Experience estimation details
        """
        try:
            # Look for experience duration patterns
            patterns = [
                r'(\d+)\+?\s*years?\s*(of\s*)?experience',
                r'experience\s*(of\s*)?(\d+)\+?\s*years?',
                r'(\d+)\s*\+\s*years?',
            ]
            
            years_mentioned = []
            for pattern in patterns:
                matches = re.findall(pattern, text, re.IGNORECASE)
                for match in matches:
                    if isinstance(match, tuple):
                        years = int(match[0])
                    else:
                        years = int(match)
                    years_mentioned.append(years)
            
            estimated_years = max(years_mentioned) if years_mentioned else None
            
            # Try to estimate from job durations
            date_pattern = r'(\d{4})\s*[-–—to]+\s*(\d{4}|present|current)'
            date_matches = re.findall(date_pattern, text, re.IGNORECASE)
            
            total_years = 0
            for start, end in date_matches:
                start_year = int(start)
                if end.lower() in ['present', 'current']:
                    from datetime import datetime
                    end_year = datetime.now().year
                else:
                    end_year = int(end)
                total_years += (end_year - start_year)
            
            return {
                'estimated_years': estimated_years or total_years or None,
                'confidence': 'high' if estimated_years else 'medium' if total_years else 'low',
                'years_mentioned': years_mentioned,
                'calculated_from_dates': total_years if total_years > 0 else None
            }
        except Exception as e:
            logger.error(f"Error estimating experience: {e}")
            return {
                'estimated_years': None,
                'confidence': 'low',
                'years_mentioned': [],
                'calculated_from_dates': None
            }
    
    def analyze_action_verbs(self, text: str) -> Dict[str, Any]:
        """
        Analyze action verb usage in resume
        
        Args:
            text: Resume text
            
        Returns:
            Action verb analysis
        """
        try:
            words = text.lower().split()
            
            # Count verbs by category
            category_counts = {}
            for category, verbs in ACTION_VERBS.items():
                count = sum(1 for word in words if word in verbs)
                category_counts[category] = count
            
            # Total action verbs
            total_verbs = sum(category_counts.values())
            
            # Most used category
            top_category = max(category_counts, key=category_counts.get) if total_verbs > 0 else None
            
            # Verb diversity score
            unique_verbs = len(set(word for word in words if word in ALL_ACTION_VERBS))
            diversity = (unique_verbs / total_verbs * 100) if total_verbs > 0 else 0
            
            return {
                'total_action_verbs': total_verbs,
                'category_breakdown': category_counts,
                'top_category': top_category,
                'verb_diversity': round(diversity, 1),
                'recommendation': self._get_verb_recommendation(category_counts)
            }
        except Exception as e:
            logger.error(f"Error analyzing action verbs: {e}")
            return {
                'total_action_verbs': 0,
                'category_breakdown': {},
                'top_category': None,
                'verb_diversity': 0,
                'recommendation': "Unable to analyze action verbs"
            }
    
    def analyze_skill_distribution(self, skills: List[str]) -> Dict[str, Any]:
        """
        Analyze distribution of skills across categories
        
        Args:
            skills: List of identified skills
            
        Returns:
            Skill distribution analysis
        """
        try:
            distribution = {}
            total_skills = len(skills)
            
            for category, category_skills in SKILLS_DATABASE.items():
                count = len([s for s in skills if s in category_skills])
                distribution[category] = {
                    'count': count,
                    'percentage': round((count / total_skills * 100), 1) if total_skills > 0 else 0
                }
            
            return {
                'total_skills': total_skills,
                'distribution': distribution,
                'breadth_score': self._calculate_skill_breadth(distribution)
            }
        except Exception as e:
            logger.error(f"Error analyzing skill distribution: {e}")
            return {
                'total_skills': 0,
                'distribution': {},
                'breadth_score': 0
            }
    
    def analyze_section_quality(self, sections: Dict[str, str]) -> Dict[str, Any]:
        """
        Analyze quality of resume sections
        
        Args:
            sections: Dictionary of section names to content
            
        Returns:
            Section quality analysis
        """
        try:
            quality_scores = {}
            
            for section_name, content in sections.items():
                word_count = self.text_utils.count_words(content)
                bullet_count = self.text_utils.count_bullet_points(content)
                
                # Quality heuristics
                score = 0
                if word_count > 20:
                    score += 40
                elif word_count > 10:
                    score += 20
                
                if bullet_count > 3:
                    score += 30
                elif bullet_count > 1:
                    score += 15
                
                if any(verb in content.lower() for verb in ALL_ACTION_VERBS):
                    score += 30
                
                quality_scores[section_name] = {
                    'word_count': word_count,
                    'bullet_points': bullet_count,
                    'quality_score': min(100, score)
                }
            
            return {
                'sections': quality_scores,
                'average_quality': round(
                    sum(s['quality_score'] for s in quality_scores.values()) / len(quality_scores), 1
                ) if quality_scores else 0
            }
        except Exception as e:
            logger.error(f"Error analyzing section quality: {e}")
            return {
                'sections': {},
                'average_quality': 0
            }
    
    def analyze_readability(self, text: str) -> Dict[str, Any]:
        """
        Analyze text readability metrics
        
        Args:
            text: Resume text
            
        Returns:
            Readability metrics
        """
        try:
            sentences = [s.strip() for s in text.split('.') if s.strip()]
            words = text.split()
            
            avg_sentence_length = len(words) / len(sentences) if sentences else 0
            avg_word_length = sum(len(w) for w in words) / len(words) if words else 0
            
            # Simple readability score (ideal: 15-20 words per sentence)
            readability_score = 100
            if avg_sentence_length > 25:
                readability_score -= 20
            elif avg_sentence_length < 10:
                readability_score -= 10
            
            if avg_word_length > 6:
                readability_score -= 10
            
            return {
                'avg_sentence_length': round(avg_sentence_length, 1),
                'avg_word_length': round(avg_word_length, 1),
                'readability_score': max(0, readability_score),
                'sentence_count': len(sentences),
                'word_count': len(words)
            }
        except Exception as e:
            logger.error(f"Error analyzing readability: {e}")
            return {
                'avg_sentence_length': 0,
                'avg_word_length': 0,
                'readability_score': 0,
                'sentence_count': 0,
                'word_count': 0
            }
    
    def analyze_keywords(self, keywords: List[str]) -> Dict[str, Any]:
        """
        Analyze keyword optimization
        
        Args:
            keywords: List of extracted keywords
            
        Returns:
            Keyword analysis
        """
        try:
            keyword_count = len(keywords)
            
            if keyword_count >= 30:
                density = 'optimal'
            elif keyword_count >= 20:
                density = 'good'
            elif keyword_count >= 10:
                density = 'low'
            else:
                density = 'very low'
            
            return {
                'total_keywords': keyword_count,
                'density': density,
                'top_keywords': keywords[:15] if keywords else []
            }
        except Exception as e:
            logger.error(f"Error analyzing keywords: {e}")
            return {
                'total_keywords': 0,
                'density': 'unknown',
                'top_keywords': []
            }
    
    def analyze_format(self, text: str) -> Dict[str, Any]:
        """
        Analyze resume formatting
        
        Args:
            text: Resume text
            
        Returns:
            Format analysis
        """
        try:
            lines = [l for l in text.split('\n') if l.strip()]
            
            # Count sections (all caps headers)
            section_headers = [l for l in lines if l.strip() and l.isupper() and len(l.split()) <= 5]
            
            # Check for consistent spacing
            has_consistent_spacing = not bool(re.search(r'\n{3,}', text))
            
            # Count bullet points
            bullet_count = self.text_utils.count_bullet_points(text)
            
            return {
                'total_lines': len(lines),
                'bullet_points': bullet_count,
                'has_consistent_spacing': has_consistent_spacing,
                'section_count': len(section_headers),
                'format_quality': 'good' if has_consistent_spacing and bullet_count > 5 else 'needs improvement'
            }
        except Exception as e:
            logger.error(f"Error analyzing format: {e}")
            return {
                'total_lines': 0,
                'bullet_points': 0,
                'has_consistent_spacing': False,
                'section_count': 0,
                'format_quality': 'unknown'
            }
    
    def _get_verb_recommendation(self, category_counts: Dict[str, int]) -> str:
        """Generate verb usage recommendations"""
        total = sum(category_counts.values())
        
        if total < 10:
            return "Use more action verbs to strengthen your resume"
        elif total < 20:
            return "Good verb usage, consider adding more variety across categories"
        elif total < 30:
            return "Strong verb usage, maintain this level"
        else:
            return "Excellent use of action verbs throughout your resume"
    
    def _calculate_skill_breadth(self, distribution: Dict[str, Any]) -> float:
        """Calculate skill breadth score"""
        categories_with_skills = sum(
            1 for cat_data in distribution.values() 
            if cat_data['count'] > 0
        )
        total_categories = len(distribution)
        
        return round((categories_with_skills / total_categories) * 100, 1) if total_categories > 0 else 0
    
    def calculate_overall_quality(self, insights: Dict[str, Any]) -> Dict[str, Any]:
        """
        Calculate overall resume quality metrics
        
        Args:
            insights: Generated insights dictionary
            
        Returns:
            Overall quality metrics
        """
        try:
            quality_metrics = {
                'skill_count': insights.get('skill_distribution', {}).get('total_skills', 0),
                'action_verbs': insights.get('action_verb_analysis', {}).get('total_action_verbs', 0),
                'readability': insights.get('readability', {}).get('readability_score', 0),
                'section_quality': insights.get('section_quality', {}).get('average_quality', 0),
                'experience_clarity': 100 if insights.get('experience_estimation', {}).get('estimated_years') else 50
            }
            
            overall = sum(quality_metrics.values()) / len(quality_metrics)
            quality_metrics['overall_quality'] = round(overall, 1)
            
            # Add quality level
            if overall >= 80:
                quality_metrics['quality_level'] = 'Excellent'
            elif overall >= 60:
                quality_metrics['quality_level'] = 'Good'
            elif overall >= 40:
                quality_metrics['quality_level'] = 'Average'
            else:
                quality_metrics['quality_level'] = 'Needs Improvement'
            
            return quality_metrics
        except Exception as e:
            logger.error(f"Error calculating overall quality: {e}")
            return {
                'skill_count': 0,
                'action_verbs': 0,
                'readability': 0,
                'section_quality': 0,
                'experience_clarity': 0,
                'overall_quality': 0,
                'quality_level': 'Unknown'
            }