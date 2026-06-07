"""
ResumeIQ - Main Application
AI-Powered Resume Analyzer & Job Matcher
Complete Production-Ready Implementation
"""

import streamlit as st
import sys
from pathlib import Path
import logging
from datetime import datetime

# Add project root to Python path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from ui.dashboard import Dashboard
from ui.theme import apply_custom_theme
from config.settings import app_config, model_config, ui_config
from core.utils import LoggingUtils

# Configure logging
LoggingUtils.setup_logging()
logger = logging.getLogger(__name__)

def initialize_session_state():
    """Initialize Streamlit session state variables"""
    if 'analysis_complete' not in st.session_state:
        st.session_state['analysis_complete'] = False
    
    if 'analysis_results' not in st.session_state:
        st.session_state['analysis_results'] = None
    
    if 'uploaded_file_name' not in st.session_state:
        st.session_state['uploaded_file_name'] = None
    
    if 'processing_time' not in st.session_state:
        st.session_state['processing_time'] = 0
    
    if 'error_message' not in st.session_state:
        st.session_state['error_message'] = None
    
    if 'app_initialized' not in st.session_state:
        st.session_state['app_initialized'] = True
        logger.info(f"{app_config.APP_NAME} v{app_config.APP_VERSION} initialized")

def setup_page_config():
    """Configure Streamlit page settings"""
    st.set_page_config(
        page_title=f"{app_config.APP_NAME} - AI Resume Analyzer",
        page_icon="🚀",
        layout="wide",
        initial_sidebar_state="collapsed",
        menu_items={
            'Get Help': 'https://github.com/yourusername/ResumeIQ',
            'Report a bug': 'https://github.com/yourusername/ResumeIQ/issues',
            'About': f"""
            # {app_config.APP_NAME} v{app_config.APP_VERSION}
            
            AI-Powered Resume Analyzer & Job Matcher
            
            **Features:**
            - ATS Resume Scoring (0-100)
            - Job Description Matching
            - Skill Gap Analysis
            - Action Verb Analysis
            - Resume Quality Insights
            
            **Privacy:** All processing is done locally on your machine.
            """
        }
    )

def inject_custom_css():
    """Inject additional custom CSS for premium styling"""
    custom_css = """
    <style>
    /* Override Streamlit's default container padding */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 1rem;
        max-width: 1400px;
    }
    
    /* Style the main container */
    .main > div {
        padding: 0;
    }
    
    /* Remove Streamlit's default padding on elements */
    .stMarkdown {
        padding: 0;
    }
    
    /* Style the file uploader */
    .stFileUploader > div {
        padding: 0;
    }
    
    .stFileUploader > div > div {
        border: 2px dashed rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 30px;
        background: rgba(255, 255, 255, 0.03);
        transition: all 0.3s ease;
    }
    
    .stFileUploader > div > div:hover {
        border-color: #6C63FF;
        background: rgba(108, 99, 255, 0.05);
        box-shadow: 0 0 30px rgba(108, 99, 255, 0.1);
    }
    
    /* Style text areas */
    .stTextArea > div > div > textarea {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        color: #E0E0E0;
        font-family: 'Inter', sans-serif;
    }
    
    .stTextArea > div > div > textarea:focus {
        border-color: #6C63FF;
        box-shadow: 0 0 20px rgba(108, 99, 255, 0.1);
    }
    
    /* Style primary button */
    .stButton > button {
        background: linear-gradient(135deg, #6C63FF 0%, #4A00E0 100%);
        color: white;
        border: none;
        padding: 15px 40px;
        border-radius: 50px;
        font-weight: 600;
        font-size: 16px;
        letter-spacing: 1px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(108, 99, 255, 0.3);
        text-transform: uppercase;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(108, 99, 255, 0.5);
        border: none;
        background: linear-gradient(135deg, #7C73FF 0%, #5A10F0 100%);
    }
    
    .stButton > button:active {
        transform: translateY(0);
        box-shadow: 0 2px 10px rgba(108, 99, 255, 0.3);
    }
    
    /* Style secondary button */
    .stButton > button[kind="secondary"] {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: none;
    }
    
    .stButton > button[kind="secondary"]:hover {
        background: rgba(255, 255, 255, 0.1);
        border-color: rgba(255, 255, 255, 0.2);
        box-shadow: 0 4px 15px rgba(255, 255, 255, 0.1);
    }
    
    /* Style success/error messages */
    .stAlert {
        background: rgba(255, 255, 255, 0.05) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 10px !important;
        backdrop-filter: blur(10px);
    }
    
    /* Style spinners */
    .stSpinner > div {
        border-color: #6C63FF !important;
    }
    
    /* Style metrics */
    [data-testid="stMetricValue"] {
        color: #6C63FF !important;
        font-weight: 700 !important;
    }
    
    [data-testid="stMetricLabel"] {
        color: #E0E0E0 !important;
        font-size: 14px !important;
    }
    
    /* Style expanders */
    .streamlit-expanderHeader {
        background: rgba(255, 255, 255, 0.03) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 10px !important;
        color: #E0E0E0 !important;
    }
    
    /* Style tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background: transparent;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        padding: 10px 20px;
        color: #E0E0E0;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, rgba(108, 99, 255, 0.2), rgba(74, 0, 224, 0.2));
        border-color: #6C63FF;
        color: #6C63FF;
    }
    
    /* Smooth scrolling */
    html {
        scroll-behavior: smooth;
    }
    
    /* Loading skeleton animation */
    @keyframes skeleton-loading {
        0% { background-position: -200% 0; }
        100% { background-position: 200% 0; }
    }
    
    .skeleton {
        background: linear-gradient(
            90deg,
            rgba(255, 255, 255, 0.05) 25%,
            rgba(255, 255, 255, 0.1) 50%,
            rgba(255, 255, 255, 0.05) 75%
        );
        background-size: 200% 100%;
        animation: skeleton-loading 1.5s infinite;
        border-radius: 10px;
    }
    
    /* Tooltip styles */
    .custom-tooltip {
        position: relative;
        display: inline-block;
        cursor: help;
    }
    
    .custom-tooltip::after {
        content: attr(data-tooltip);
        position: absolute;
        bottom: 100%;
        left: 50%;
        transform: translateX(-50%);
        padding: 8px 12px;
        background: rgba(15, 12, 41, 0.95);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 8px;
        color: white;
        font-size: 12px;
        white-space: nowrap;
        opacity: 0;
        pointer-events: none;
        transition: opacity 0.3s;
        margin-bottom: 10px;
    }
    
    .custom-tooltip:hover::after {
        opacity: 1;
    }
    
    /* Responsive adjustments */
    @media (max-width: 768px) {
        .block-container {
            padding: 1rem;
        }
        
        .stButton > button {
            padding: 10px 30px;
            font-size: 14px;
        }
    }
    
    /* Print-friendly styles */
    @media print {
        .stButton, .stFileUploader, .stTextArea {
            display: none !important;
        }
        
        body {
            background: white !important;
            color: black !important;
        }
    }
    </style>
    """
    st.markdown(custom_css, unsafe_allow_html=True)

def show_welcome_message():
    """Display welcome message for first-time users"""
    if st.session_state.get('app_initialized', False):
        # Show a subtle welcome toast
        st.toast(f'🚀 Welcome to {app_config.APP_NAME}!', icon='👋')
        st.session_state['app_initialized'] = False

def show_sidebar_info():
    """Display app information in sidebar"""
    with st.sidebar:
        st.markdown(f"""
        <div style="text-align: center; padding: 20px 0;">
            <div style="font-size: 40px; margin-bottom: 10px;">🚀</div>
            <h2 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                       -webkit-background-clip: text;
                       -webkit-text-fill-color: transparent;
                       margin: 0;">
                {app_config.APP_NAME}
            </h2>
            <p style="color: #A0A0A0; font-size: 12px;">v{app_config.APP_VERSION}</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Quick stats
        col1, col2 = st.columns(2)
        with col1:
            st.metric("📄 Files", "PDF/DOCX")
        with col2:
            st.metric("⚡ Speed", "Real-time")
        
        st.markdown("---")
        
        # Features list
        st.markdown("### ✨ Features")
        features = [
            "📊 ATS Scoring (0-100)",
            "🎯 JD Matching",
            "🔍 Skill Analysis",
            "💪 Verb Analysis",
            "📈 Quality Insights",
            "💡 Recommendations"
        ]
        for feature in features:
            st.markdown(f"- {feature}")
        
        st.markdown("---")
        
        # Tips section
        st.markdown("### 💡 Tips")
        tips = [
            "Use bullet points in resume",
            "Include metrics & numbers",
            "Add relevant keywords",
            "Keep format consistent"
        ]
        for tip in tips:
            st.markdown(f"• {tip}")
        
        st.markdown("---")
        
        # Footer
        st.markdown(f"""
        <div style="text-align: center; font-size: 12px; color: #A0A0A0;">
            <p>🔒 Privacy First</p>
            <p>All processing is local</p>
            <p>No data is stored</p>
            <hr>
            <p>© 2024 {app_config.APP_NAME}</p>
            <p>Made with ❤️</p>
        </div>
        """, unsafe_allow_html=True)

def show_footer():
    """Display application footer"""
    st.markdown("""
    <div style="text-align: center; padding: 30px 20px; margin-top: 40px;">
        <hr style="border-color: rgba(255,255,255,0.1); margin-bottom: 20px;">
        <div style="display: flex; justify-content: center; gap: 30px; margin-bottom: 20px;">
            <span style="color: #A0A0A0; font-size: 14px;">
                ⚡ Real-time Analysis
            </span>
            <span style="color: #A0A0A0; font-size: 14px;">
                🔒 Privacy First
            </span>
            <span style="color: #A0A0A0; font-size: 14px;">
                📊 Data-Driven Insights
            </span>
        </div>
        <p style="color: #A0A0A0; font-size: 14px; margin: 0;">
            {app_name} v{version} | Built with Streamlit & AI
        </p>
        <p style="color: #666; font-size: 12px; margin-top: 5px;">
            © {year} ResumeIQ. All rights reserved.
        </p>
    </div>
    """.format(
        app_name=app_config.APP_NAME,
        version=app_config.APP_VERSION,
        year=datetime.now().year
    ), unsafe_allow_html=True)

def handle_errors():
    """Global error handler"""
    if st.session_state.get('error_message'):
        st.error(st.session_state['error_message'])
        if st.button("Clear Error"):
            st.session_state['error_message'] = None
            st.rerun()

def main():
    """Main application entry point"""
    try:
        # Configure page
        setup_page_config()
        
        # Apply theme
        apply_custom_theme()
        
        # Inject custom CSS
        inject_custom_css()
        
        # Initialize session state
        initialize_session_state()
        
        # Show welcome message
        show_welcome_message()
        
        # Show sidebar
        show_sidebar_info()
        
        # Handle any errors
        handle_errors()
        
        # Create and render dashboard
        dashboard = Dashboard()
        dashboard.render()
        
        # Show footer
        show_footer()
        
    except Exception as e:
        logger.error(f"Application error: {e}", exc_info=True)
        st.error(f"""
        ### Oops! Something went wrong 😔
        
        **Error:** {str(e)}
        
        Please try:
        1. Refreshing the page
        2. Clearing your browser cache
        3. Checking your file format
        
        If the problem persists, please [report this issue](https://github.com/yourusername/ResumeIQ/issues).
        """)

def run_dev_mode():
    """Run in development mode with additional debugging"""
    import os
    os.environ['STREAMLIT_ENV'] = 'development'
    logger.setLevel(logging.DEBUG)
    logger.info("Running in development mode")
    main()

if __name__ == "__main__":
    # Check for development mode flag
    import sys
    if '--dev' in sys.argv:
        run_dev_mode()
    else:
        main()