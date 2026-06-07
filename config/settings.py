"""
ResumeIQ Configuration Settings
Central configuration management for the application
"""

import os
from pathlib import Path
from dataclasses import dataclass, field
from typing import Dict, List, Any

# Base paths
BASE_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = BASE_DIR / "assets"
DATA_DIR = BASE_DIR / "data"
SAMPLE_DIR = BASE_DIR / "sample"
LOGS_DIR = BASE_DIR / "logs"

@dataclass
class AppConfig:
    """Main application configuration"""
    
    # App Info
    APP_NAME: str = "ResumeIQ"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = "AI-Powered Resume Analyzer & Optimizer"
    APP_AUTHOR: str = "ResumeIQ Team"
    
    # File Upload
    MAX_FILE_SIZE_MB: int = 10
    ALLOWED_EXTENSIONS: List[str] = field(default_factory=lambda: ["pdf", "docx"])
    
    # ATS Scoring Weights
    ATS_WEIGHTS: Dict[str, float] = field(default_factory=lambda: {
        "contact_info": 0.10,
        "resume_sections": 0.15,
        "action_verbs": 0.15,
        "quantified_achievements": 0.20,
        "keyword_density": 0.15,
        "formatting_quality": 0.15,
        "resume_length": 0.10
    })
    
    # Score Levels
    SCORE_LEVELS: Dict[str, tuple] = field(default_factory=lambda: {
        "Excellent": (85, 100),
        "Good": (70, 84),
        "Average": (50, 69),
        "Needs Improvement": (0, 49)
    })
    
    # NLP Models
    SENTENCE_TRANSFORMER_MODEL: str = "all-MiniLM-L6-v2"
    
    # YAKE Keyword Extraction
    YAKE_PARAMS: Dict[str, Any] = field(default_factory=lambda: {
        "lan": "en",
        "n": 2,
        "dedupLim": 0.9,
        "dedupFunc": "seqm",
        "windowsSize": 1,
        "top": 20,
        "features": None
    })
    
    # UI Theme Colors
    COLORS: Dict[str, str] = field(default_factory=lambda: {
        "primary": "#6C63FF",
        "secondary": "#4A00E0",
        "accent": "#8E2DE2",
        "background_dark": "#0F0C29",
        "background_mid": "#302B63",
        "background_light": "#24243E",
        "text_primary": "#FFFFFF",
        "text_secondary": "#E0E0E0",
        "success": "#00F2FE",
        "warning": "#F2994A",
        "error": "#EB5757",
        "glass_bg": "rgba(255, 255, 255, 0.05)",
        "glass_border": "rgba(255, 255, 255, 0.1)",
        "card_bg": "rgba(255, 255, 255, 0.08)"
    })
    
    # Resume Sections
    RESUME_SECTIONS: List[str] = field(default_factory=lambda: [
        "summary",
        "experience",
        "education",
        "skills",
        "projects",
        "certifications",
        "achievements",
        "languages",
        "interests"
    ])
    
    # Required Contact Fields
    REQUIRED_CONTACT_FIELDS: List[str] = field(default_factory=lambda: [
        "email",
        "phone",
        "name"
    ])
    
    # Action Verbs Database
    ACTION_VERB_CATEGORIES: Dict[str, List[str]] = field(default_factory=lambda: {
        "leadership": ["led", "managed", "directed", "supervised", "coordinated"],
        "achievement": ["achieved", "improved", "increased", "reduced", "streamlined"],
        "innovation": ["created", "designed", "developed", "implemented", "launched"],
        "analysis": ["analyzed", "evaluated", "assessed", "researched", "investigated"],
        "communication": ["presented", "negotiated", "collaborated", "facilitated", "mediated"]
    })

@dataclass
class ModelConfig:
    """ML Model configurations"""
    
    # Sentence Transformer
    EMBEDDING_DIMENSION: int = 384
    SIMILARITY_THRESHOLD: float = 0.6
    
    # Text Processing
    MIN_WORD_COUNT: int = 100
    OPTIMAL_WORD_COUNT: int = 600
    MAX_WORD_COUNT: int = 1000
    
    # Keyword Analysis
    MIN_KEYWORD_FREQUENCY: int = 2
    MAX_KEYWORDS: int = 30

@dataclass
class UIConfig:
    """UI/UX Configuration"""
    
    # Layout
    SIDEBAR_WIDTH: int = 400
    CONTENT_MAX_WIDTH: int = 1200
    
    # Animations
    ANIMATION_DURATION: float = 0.3
    PROGRESS_BAR_HEIGHT: int = 6
    
    # Cards
    CARD_BORDER_RADIUS: int = 15
    CARD_PADDING: int = 20
    GLASS_BLUR: int = 10
    
    # Charts
    CHART_HEIGHT: int = 300
    CHART_COLORS: List[str] = field(default_factory=lambda: [
        "#6C63FF", "#4A00E0", "#8E2DE2", "#00F2FE", "#F2994A"
    ])

# Initialize configurations
app_config = AppConfig()
model_config = ModelConfig()
ui_config = UIConfig()

# Create necessary directories
for dir_path in [ASSETS_DIR, DATA_DIR, SAMPLE_DIR, LOGS_DIR]:
    dir_path.mkdir(parents=True, exist_ok=True)