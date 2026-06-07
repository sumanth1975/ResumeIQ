"""
ResumeIQ - Keyword Extractor Module
Advanced keyword extraction using YAKE and custom NLP techniques
"""

import logging
from typing import List, Dict, Any, Set, Optional
import yake
from collections import Counter
import re

from config.settings import app_config
from core.utils import TextUtils
from data.skills_db import ALL_SKILLS

logger = logging.getLogger(__name__)

class KeywordExtractor:
    """Extract and analyze keywords from resume and job descriptions"""
    
    def __init__(self):
        self.text_utils = TextUtils()
        self.yake_extractor = None
        self._initialize_yake()
        
        # Common stop words to filter out
        self.stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to',
            'for', 'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are',
            'were', 'be', 'been', 'being', 'have', 'has', 'had', 'do',
            'does', 'did', 'will', 'would', 'could', 'should', 'may',
            'might', 'shall', 'can', 'need', 'dare', 'ought', 'used',
            'this', 'that', 'these', 'those', 'i', 'me', 'my', 'we', 'our',
            'you', 'your', 'he', 'she', 'it', 'they', 'them', 'their',
            'what', 'which', 'who', 'whom', 'when', 'where', 'why', 'how',
            'all', 'each', 'every', 'both', 'few', 'more', 'most', 'other',
            'some', 'such', 'no', 'nor', 'not', 'only', 'own', 'same',
            'so', 'than', 'too', 'very', 'just', 'about', 'above', 'after',
            'again', 'against', 'between', 'during', 'through', 'while',
            'over', 'under', 'out', 'off', 'up', 'down', 'here', 'there',
            'then', 'now', 'also', 'if', 'else', 'or', 'because', 'until',
            'since', 'though', 'although', 'while', 'whether', 'before'
        }
    
    def _initialize_yake(self):
        """Initialize YAKE keyword extractor"""
        try:
            self.yake_extractor = yake.KeywordExtractor(
                lan=app_config.YAKE_PARAMS.get('lan', 'en'),
                n=app_config.YAKE_PARAMS.get('n', 2),
                dedupLim=app_config.YAKE_PARAMS.get('dedupLim', 0.9),
                dedupFunc=app_config.YAKE_PARAMS.get('dedupFunc', 'seqm'),
                windowsSize=app_config.YAKE_PARAMS.get('windowsSize', 1),
                top=app_config.YAKE_PARAMS.get('top', 20),
                features=None
            )
            logger.info("YAKE keyword extractor initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize YAKE: {e}")
            self.yake_extractor = None
    
    def extract_keywords(self, text: str, top_n: int = 20) -> List[str]:
        """
        Extract keywords from text using YAKE
        
        Args:
            text: Input text to extract keywords from
            top_n: Number of top keywords to return
            
        Returns:
            List of extracted keywords
        """
        try:
            if not text or not text.strip():
                return []
            
            cleaned_text = self.text_utils.clean_text(text)
            
            # Try YAKE extraction
            keywords = []
            if self.yake_extractor:
                try:
                    yake_keywords = self.yake_extractor.extract_keywords(cleaned_text)
                    keywords = [kw[0] for kw in yake_keywords[:top_n]]
                except Exception as e:
                    logger.warning(f"YAKE extraction failed, using fallback: {e}")
            
            # Fallback: frequency-based extraction if YAKE fails
            if not keywords:
                keywords = self._frequency_based_extraction(cleaned_text, top_n)
            
            # Filter and clean keywords
            keywords = self._filter_keywords(keywords)
            
            logger.info(f"Extracted {len(keywords)} keywords")
            return keywords[:top_n]
            
        except Exception as e:
            logger.error(f"Error extracting keywords: {e}")
            return []
    
    def extract_keywords_with_scores(self, text: str, top_n: int = 20) -> List[Dict[str, Any]]:
        """
        Extract keywords with relevance scores
        
        Args:
            text: Input text
            top_n: Number of top keywords
            
        Returns:
            List of dictionaries with keyword and score
        """
        try:
            if not self.yake_extractor:
                return []
            
            cleaned_text = self.text_utils.clean_text(text)
            yake_results = self.yake_extractor.extract_keywords(cleaned_text)
            
            keywords_with_scores = []
            for keyword, score in yake_results[:top_n]:
                # YAKE returns lower scores for more important keywords
                # Normalize to 0-100 where higher is better
                normalized_score = max(0, min(100, (1 - score) * 100))
                
                keywords_with_scores.append({
                    'keyword': keyword,
                    'score': round(normalized_score, 1),
                    'raw_score': round(score, 4)
                })
            
            return keywords_with_scores
            
        except Exception as e:
            logger.error(f"Error extracting keywords with scores: {e}")
            return []
    
    def extract_skills_keywords(self, text: str) -> Dict[str, List[str]]:
        """
        Extract skill-related keywords from text
        
        Args:
            text: Resume or JD text
            
        Returns:
            Dictionary with categorized skills
        """
        try:
            from data.skills_db import SKILLS_DATABASE
            
            text_lower = text.lower()
            found_skills = {}
            
            for category, skills in SKILLS_DATABASE.items():
                category_skills = []
                for skill in skills:
                    if skill.lower() in text_lower:
                        category_skills.append(skill)
                if category_skills:
                    found_skills[category] = category_skills
            
            return found_skills
            
        except Exception as e:
            logger.error(f"Error extracting skills keywords: {e}")
            return {}
    
    def compare_keywords(self, resume_keywords: List[str], 
                        jd_keywords: List[str]) -> Dict[str, Any]:
        """
        Compare keywords between resume and job description
        
        Args:
            resume_keywords: Keywords from resume
            jd_keywords: Keywords from job description
            
        Returns:
            Dictionary with matching and missing keywords
        """
        try:
            resume_set = set(resume_keywords)
            jd_set = set(jd_keywords)
            
            matching = list(resume_set & jd_set)
            missing = list(jd_set - resume_set)
            extra = list(resume_set - jd_set)
            
            # Calculate match percentage
            total_jd_keywords = len(jd_set)
            match_percentage = (len(matching) / total_jd_keywords * 100) if total_jd_keywords > 0 else 0
            
            return {
                'matching_keywords': matching,
                'missing_keywords': missing,
                'extra_keywords': extra,
                'match_percentage': round(match_percentage, 1),
                'total_resume_keywords': len(resume_set),
                'total_jd_keywords': total_jd_keywords
            }
            
        except Exception as e:
            logger.error(f"Error comparing keywords: {e}")
            return {
                'matching_keywords': [],
                'missing_keywords': [],
                'extra_keywords': [],
                'match_percentage': 0,
                'total_resume_keywords': 0,
                'total_jd_keywords': 0
            }
    
    def extract_ngrams(self, text: str, n: int = 2, top_n: int = 10) -> List[str]:
        """
        Extract important n-grams from text
        
        Args:
            text: Input text
            n: N-gram size (2 for bigrams, 3 for trigrams)
            top_n: Number of top n-grams to return
            
        Returns:
            List of important n-grams
        """
        try:
            words = text.lower().split()
            
            # Generate n-grams
            ngrams = []
            for i in range(len(words) - n + 1):
                ngram = ' '.join(words[i:i+n])
                # Filter out n-grams with stop words
                if not all(w in self.stop_words for w in ngram.split()):
                    ngrams.append(ngram)
            
            # Count frequencies
            ngram_freq = Counter(ngrams)
            
            # Return top n-grams
            return [ngram for ngram, _ in ngram_freq.most_common(top_n)]
            
        except Exception as e:
            logger.error(f"Error extracting n-grams: {e}")
            return []
    
    def _frequency_based_extraction(self, text: str, top_n: int = 20) -> List[str]:
        """
        Fallback frequency-based keyword extraction
        
        Args:
            text: Input text
            top_n: Number of keywords to return
            
        Returns:
            List of keywords
        """
        try:
            words = text.lower().split()
            
            # Filter words
            filtered_words = [
                w for w in words 
                if len(w) > 3 
                and w.isalpha() 
                and w not in self.stop_words
            ]
            
            # Count frequencies
            word_freq = Counter(filtered_words)
            
            # Return top words
            return [word for word, _ in word_freq.most_common(top_n)]
            
        except Exception as e:
            logger.error(f"Error in frequency-based extraction: {e}")
            return []
    
    def _filter_keywords(self, keywords: List[str]) -> List[str]:
        """
        Filter and clean extracted keywords
        
        Args:
            keywords: Raw keywords list
            
        Returns:
            Filtered keywords
        """
        filtered = []
        seen = set()
        
        for keyword in keywords:
            # Clean keyword
            kw = keyword.strip().lower()
            
            # Skip if too short
            if len(kw) < 3:
                continue
            
            # Skip if only stop words
            if all(w in self.stop_words for w in kw.split()):
                continue
            
            # Skip duplicates (case-insensitive)
            if kw in seen:
                continue
            
            seen.add(kw)
            filtered.append(keyword)
        
        return filtered
    
    def extract_action_keywords(self, text: str) -> List[str]:
        """
        Extract action-oriented keywords from text
        
        Args:
            text: Resume text
            
        Returns:
            List of action keywords
        """
        try:
            from data.action_verbs import ALL_ACTION_VERBS
            
            words = text.lower().split()
            action_words = [w for w in words if w in ALL_ACTION_VERBS]
            
            # Count and return unique action verbs
            action_freq = Counter(action_words)
            return [word for word, _ in action_freq.most_common(20)]
            
        except Exception as e:
            logger.error(f"Error extracting action keywords: {e}")
            return []
    
    def get_keyword_density(self, text: str, keyword: str) -> float:
        """
        Calculate density of a specific keyword in text
        
        Args:
            text: Input text
            keyword: Keyword to check
            
        Returns:
            Keyword density as percentage
        """
        try:
            words = text.lower().split()
            keyword_count = sum(1 for w in words if keyword.lower() in w)
            total_words = len(words)
            
            density = (keyword_count / total_words * 100) if total_words > 0 else 0
            return round(density, 2)
            
        except Exception as e:
            logger.error(f"Error calculating keyword density: {e}")
            return 0.0
    
    def suggest_keywords(self, resume_keywords: List[str], 
                        industry: str = "technology") -> List[str]:
        """
        Suggest additional keywords based on industry
        
        Args:
            resume_keywords: Current keywords in resume
            industry: Target industry
            
        Returns:
            List of suggested keywords
        """
        try:
            from data.skills_db import SKILLS_DATABASE
            
            # Get industry-specific skills
            industry_skills = set()
            
            if industry.lower() == "technology":
                categories = ["programming_languages", "web_development", 
                            "cloud_devops", "databases"]
            elif industry.lower() == "data_science":
                categories = ["data_science", "programming_languages", "databases"]
            else:
                categories = list(SKILLS_DATABASE.keys())
            
            for category in categories:
                if category in SKILLS_DATABASE:
                    industry_skills.update(SKILLS_DATABASE[category])
            
            # Find skills not in resume
            resume_skills_set = set(resume_keywords)
            suggested = list(industry_skills - resume_skills_set)
            
            return suggested[:15]  # Return top 15 suggestions
            
        except Exception as e:
            logger.error(f"Error suggesting keywords: {e}")
            return []