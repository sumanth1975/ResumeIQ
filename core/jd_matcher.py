"""
ResumeIQ - Job Description Matcher Module
Matches resume against job descriptions using NLP
"""

import logging
from typing import Dict, List, Tuple, Optional
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

from config.settings import app_config, model_config

logger = logging.getLogger(__name__)

class JobDescriptionMatcher:
    """Match resumes against job descriptions using sentence transformers"""
    
    def __init__(self):
        self.model = None
        self.model_name = app_config.SENTENCE_TRANSFORMER_MODEL
        self._load_model()
    
    def _load_model(self):
        """Load the sentence transformer model"""
        try:
            logger.info(f"Loading model: {self.model_name}")
            self.model = SentenceTransformer(self.model_name)
            logger.info("Model loaded successfully")
        except Exception as e:
            logger.error(f"Error loading model: {e}")
            raise
    
    def match(self, resume_text: str, jd_text: str) -> Dict:
        """
        Match resume against job description
        
        Args:
            resume_text: Parsed resume text
            jd_text: Job description text
            
        Returns:
            Dictionary with matching results
        """
        try:
            if not resume_text or not jd_text:
                return self._empty_result("Missing text for comparison")
            
            # Generate embeddings
            resume_embedding = self.model.encode([resume_text])[0]
            jd_embedding = self.model.encode([jd_text])[0]
            
            # Calculate overall similarity
            overall_similarity = cosine_similarity(
                [resume_embedding], [jd_embedding]
            )[0][0]
            
            # Calculate match percentage
            match_percentage = round(float(overall_similarity) * 100, 1)
            
            # Extract skills from both
            resume_skills = self._extract_skills(resume_text)
            jd_skills = self._extract_skills(jd_text)
            
            # Find matching and missing skills
            matching_skills = list(resume_skills & jd_skills)
            missing_skills = list(jd_skills - resume_skills)
            
            # Section-wise similarity
            section_scores = self._calculate_section_similarity(
                resume_text, jd_text
            )
            
            result = {
                'match_percentage': match_percentage,
                'matching_skills': matching_skills,
                'missing_skills': missing_skills,
                'section_scores': section_scores,
                'overall_similarity': float(overall_similarity)
            }
            
            logger.info(f"JD Match: {match_percentage}%")
            return result
            
        except Exception as e:
            logger.error(f"Error in JD matching: {e}")
            return self._empty_result(f"Matching error: {str(e)}")
    
    def _extract_skills(self, text: str) -> set:
        """Extract skills from text"""
        from data.skills_db import ALL_SKILLS
        
        text_lower = text.lower()
        found_skills = set()
        
        for skill in ALL_SKILLS:
            if skill.lower() in text_lower:
                found_skills.add(skill)
        
        return found_skills
    
    def _calculate_section_similarity(
        self, resume_text: str, jd_text: str
    ) -> Dict[str, float]:
        """Calculate similarity scores for different sections"""
        from core.resume_parser import ResumeParser
        
        parser = ResumeParser()
        resume_sections = parser.detect_sections(resume_text)
        
        section_scores = {}
        
        # Compare each resume section with the entire JD
        for section_name, section_content in resume_sections.items():
            if section_content:
                section_emb = self.model.encode([section_content])[0]
                jd_emb = self.model.encode([jd_text])[0]
                
                similarity = cosine_similarity(
                    [section_emb], [jd_emb]
                )[0][0]
                
                section_scores[section_name.title()] = round(float(similarity) * 100, 1)
        
        return section_scores
    
    def extract_keywords_from_jd(self, jd_text: str, top_n: int = 20) -> List[str]:
        """
        Extract important keywords from job description
        
        Args:
            jd_text: Job description text
            top_n: Number of keywords to extract
            
        Returns:
            List of important keywords
        """
        from yake import KeywordExtractor
        
        try:
            kw_extractor = KeywordExtractor(
                lan=app_config.YAKE_PARAMS['lan'],
                n=app_config.YAKE_PARAMS['n'],
                dedupLim=app_config.YAKE_PARAMS['dedupLim'],
                top=top_n,
                features=None
            )
            
            keywords = kw_extractor.extract_keywords(jd_text)
            return [kw[0] for kw in keywords]
            
        except Exception as e:
            logger.error(f"Error extracting keywords: {e}")
            return []
    
    def _empty_result(self, error_msg: str = "") -> Dict:
        """Return empty result structure"""
        return {
            'match_percentage': 0,
            'matching_skills': [],
            'missing_skills': [],
            'section_scores': {},
            'overall_similarity': 0,
            'error': error_msg
        }