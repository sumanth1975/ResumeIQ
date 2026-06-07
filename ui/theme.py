"""
ResumeIQ - Theme Configuration
Custom CSS and styling for premium UI
"""

import streamlit as st

def apply_custom_theme():
    """Apply custom CSS theme to Streamlit app"""
    
    # Hide Streamlit default elements
    hide_streamlit_style = """
        <style>
        #MainMenu {visibility: hidden;}
        header {visibility: hidden;}
        footer {visibility: hidden;}
        .stDeployButton {display: none;}
        </style>
    """
    st.markdown(hide_streamlit_style, unsafe_allow_html=True)
    
    # Custom CSS
    custom_css = """
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Poppins:wght@400;500;600;700&display=swap');
    
    /* Root Variables */
    :root {
        --primary: #6C63FF;
        --secondary: #4A00E0;
        --accent: #8E2DE2;
        --gradient-1: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        --gradient-2: linear-gradient(135deg, #6C63FF 0%, #4A00E0 100%);
        --gradient-3: linear-gradient(135deg, #8E2DE2 0%, #4A00E0 100%);
        --glass-bg: rgba(255, 255, 255, 0.05);
        --glass-border: rgba(255, 255, 255, 0.1);
        --glass-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        --text-primary: #FFFFFF;
        --text-secondary: #E0E0E0;
        --text-muted: #A0A0A0;
        --success: #00F2FE;
        --warning: #F2994A;
        --error: #EB5757;
    }
    
    /* Global Styles */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    body {
        background: linear-gradient(135deg, #0F0C29 0%, #302B63 50%, #24243E 100%);
        color: var(--text-primary);
    }
    
    /* Animated Background */
    .animated-bg {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        z-index: -1;
        background: linear-gradient(-45deg, #0F0C29, #302B63, #24243E, #6C63FF);
        background-size: 400% 400%;
        animation: gradient 15s ease infinite;
    }
    
    @keyframes gradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Glassmorphism Card */
    .glass-card {
        background: var(--glass-bg);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-radius: 15px;
        border: 1px solid var(--glass-border);
        box-shadow: var(--glass-shadow);
        padding: 25px;
        margin-bottom: 20px;
        transition: all 0.3s ease;
    }
    
    .glass-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px 0 rgba(31, 38, 135, 0.5);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    /* ATS Score Circle */
    .ats-score-circle {
        width: 200px;
        height: 200px;
        border-radius: 50%;
        background: var(--gradient-2);
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0 auto;
        position: relative;
        box-shadow: 0 0 30px rgba(108, 99, 255, 0.3);
        animation: pulse 2s ease-in-out infinite;
    }
    
    .ats-score-inner {
        width: 170px;
        height: 170px;
        border-radius: 50%;
        background: rgba(15, 12, 41, 0.9);
        display: flex;
        align-items: center;
        justify-content: center;
        flex-direction: column;
    }
    
    .ats-score-value {
        font-size: 48px;
        font-weight: 700;
        background: var(--gradient-2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .ats-score-label {
        font-size: 14px;
        color: var(--text-secondary);
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    @keyframes pulse {
        0% { box-shadow: 0 0 0 0 rgba(108, 99, 255, 0.4); }
        70% { box-shadow: 0 0 0 20px rgba(108, 99, 255, 0); }
        100% { box-shadow: 0 0 0 0 rgba(108, 99, 255, 0); }
    }
    
    /* Gradient Buttons */
    .gradient-btn {
        background: var(--gradient-2);
        color: white;
        border: none;
        padding: 12px 30px;
        border-radius: 50px;
        font-weight: 600;
        font-size: 16px;
        cursor: pointer;
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 1px;
        box-shadow: 0 4px 15px rgba(108, 99, 255, 0.3);
    }
    
    .gradient-btn:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(108, 99, 255, 0.5);
    }
    
    /* Skill Tags */
    .skill-tag {
        display: inline-block;
        padding: 6px 14px;
        margin: 4px;
        background: var(--gradient-1);
        color: white;
        border-radius: 20px;
        font-size: 13px;
        font-weight: 500;
        transition: all 0.3s ease;
        cursor: default;
    }
    
    .skill-tag:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
    }
    
    .skill-tag.missing {
        background: linear-gradient(135deg, #EB5757 0%, #F2994A 100%);
        opacity: 0.7;
    }
    
    /* Progress Bar */
    .progress-container {
        width: 100%;
        background: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        overflow: hidden;
        margin: 10px 0;
    }
    
    .progress-bar {
        height: 8px;
        background: var(--gradient-2);
        border-radius: 10px;
        transition: width 0.5s ease;
        position: relative;
        overflow: hidden;
    }
    
    .progress-bar::after {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
        animation: shimmer 2s infinite;
    }
    
    @keyframes shimmer {
        100% { left: 100%; }
    }
    
    /* Score Cards */
    .score-card {
        text-align: center;
        padding: 20px;
        background: var(--glass-bg);
        border-radius: 15px;
        border: 1px solid var(--glass-border);
        transition: all 0.3s ease;
    }
    
    .score-card:hover {
        transform: translateY(-3px);
        border-color: var(--primary);
    }
    
    .score-value {
        font-size: 36px;
        font-weight: 700;
        color: var(--primary);
    }
    
    .score-label {
        font-size: 14px;
        color: var(--text-secondary);
        margin-top: 5px;
    }
    
    /* Animated Entrance */
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeInLeft {
        from {
            opacity: 0;
            transform: translateX(-30px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    @keyframes fadeInRight {
        from {
            opacity: 0;
            transform: translateX(30px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    .animate-fade-in-up {
        animation: fadeInUp 0.6s ease-out;
    }
    
    .animate-fade-in-left {
        animation: fadeInLeft 0.6s ease-out;
    }
    
    .animate-fade-in-right {
        animation: fadeInRight 0.6s ease-out;
    }
    
    /* Section Headers */
    .section-header {
        font-size: 24px;
        font-weight: 700;
        background: var(--gradient-1);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 20px;
        position: relative;
    }
    
    .section-header::after {
        content: '';
        position: absolute;
        bottom: -5px;
        left: 0;
        width: 60px;
        height: 3px;
        background: var(--gradient-1);
        border-radius: 3px;
    }
    
    /* Info Box */
    .info-box {
        padding: 15px;
        background: rgba(108, 99, 255, 0.1);
        border-left: 3px solid var(--primary);
        border-radius: 8px;
        margin: 15px 0;
    }
    
    /* Recommendation Cards */
    .recommendation-card {
        padding: 15px;
        background: var(--glass-bg);
        border-radius: 10px;
        border: 1px solid var(--glass-border);
        margin: 10px 0;
        transition: all 0.3s ease;
    }
    
    .recommendation-card:hover {
        border-color: var(--primary);
        background: rgba(108, 99, 255, 0.1);
    }
    
    /* Custom Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.05);
    }
    
    ::-webkit-scrollbar-thumb {
        background: var(--gradient-2);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: var(--gradient-1);
    }
    
    /* File Uploader */
    .upload-area {
        border: 2px dashed var(--glass-border);
        border-radius: 15px;
        padding: 40px;
        text-align: center;
        transition: all 0.3s ease;
        cursor: pointer;
    }
    
    .upload-area:hover {
        border-color: var(--primary);
        background: rgba(108, 99, 255, 0.05);
    }
    
    /* Match Indicator */
    .match-indicator {
        display: inline-block;
        width: 12px;
        height: 12px;
        border-radius: 50%;
        margin-right: 8px;
    }
    
    .match-high {
        background: var(--success);
        box-shadow: 0 0 10px var(--success);
    }
    
    .match-medium {
        background: var(--warning);
        box-shadow: 0 0 10px var(--warning);
    }
    
    .match-low {
        background: var(--error);
        box-shadow: 0 0 10px var(--error);
    }
    
    /* Stats Grid */
    .stats-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
        gap: 15px;
        margin: 20px 0;
    }
    
    /* Badge */
    .badge {
        display: inline-block;
        padding: 5px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .badge-primary {
        background: rgba(108, 99, 255, 0.2);
        color: var(--primary);
    }
    
    .badge-success {
        background: rgba(0, 242, 254, 0.2);
        color: var(--success);
    }
    
    .badge-warning {
        background: rgba(242, 153, 74, 0.2);
        color: var(--warning);
    }
    
    /* Tooltip */
    .tooltip {
        position: relative;
        display: inline-block;
        cursor: help;
    }
    
    .tooltip .tooltip-text {
        visibility: hidden;
        background: var(--glass-bg);
        backdrop-filter: blur(10px);
        color: var(--text-primary);
        text-align: center;
        padding: 10px;
        border-radius: 8px;
        position: absolute;
        z-index: 1;
        bottom: 125%;
        left: 50%;
        transform: translateX(-50%);
        opacity: 0;
        transition: opacity 0.3s;
        white-space: nowrap;
        border: 1px solid var(--glass-border);
    }
    
    .tooltip:hover .tooltip-text {
        visibility: visible;
        opacity: 1;
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .ats-score-circle {
            width: 150px;
            height: 150px;
        }
        
        .ats-score-inner {
            width: 130px;
            height: 130px;
        }
        
        .ats-score-value {
            font-size: 36px;
        }
        
        .stats-grid {
            grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
        }
    }
    </style>
    """
    
    st.markdown(custom_css, unsafe_allow_html=True)

def get_animations():
    """Return animation CSS"""
    animations_css = """
    <style>
    /* Floating Animation */
    @keyframes float {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
        100% { transform: translateY(0px); }
    }
    
    .float-animation {
        animation: float 3s ease-in-out infinite;
    }
    
    /* Glow Effect */
    .glow {
        box-shadow: 0 0 20px rgba(108, 99, 255, 0.3);
        transition: box-shadow 0.3s ease;
    }
    
    .glow:hover {
        box-shadow: 0 0 40px rgba(108, 99, 255, 0.6);
    }
    
    /* Rotating Gradient Border */
    @keyframes rotate {
        100% { transform: rotate(360deg); }
    }
    
    .rotating-border {
        position: relative;
        overflow: hidden;
    }
    
    .rotating-border::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: conic-gradient(transparent, var(--primary), transparent);
        animation: rotate 4s linear infinite;
    }
    </style>
    """
    st.markdown(animations_css, unsafe_allow_html=True)