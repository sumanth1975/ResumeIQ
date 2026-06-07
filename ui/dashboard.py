"""
ResumeIQ - Dashboard Layout
Main dashboard layout and orchestration
"""

import streamlit as st
from typing import Optional
from pathlib import Path
import tempfile
import time

from ui.components import UIComponents
from ui.theme import apply_custom_theme, get_animations
from core.text_extractor import TextExtractor
from core.resume_parser import ResumeParser
from core.ats_scoring import ATSScorer
from core.jd_matcher import JobDescriptionMatcher
from core.insights import InsightsGenerator

class Dashboard:
    """Main dashboard orchestrator for ResumeIQ"""
    
    def __init__(self):
        self.text_extractor = TextExtractor()
        self.resume_parser = ResumeParser()
        self.ats_scorer = ATSScorer()
        self.jd_matcher = JobDescriptionMatcher()
        self.insights_generator = InsightsGenerator()
        self.ui = UIComponents()
    
    def render(self):
        """Render the complete dashboard"""
        # Apply custom theme
        apply_custom_theme()
        get_animations()
        
        # Create animated background
        st.markdown('<div class="animated-bg"></div>', unsafe_allow_html=True)
        
        # Hero section
        self.ui.create_hero_section()
        
        # Main layout
        left_col, right_col = st.columns([1, 1.5])
        
        with left_col:
            self._render_input_section()
        
        with right_col:
            self._render_results_section()
    
    def _render_input_section(self):
        """Render the input section (left side)"""
        st.markdown("""
        <div class="glass-card animate-fade-in-left">
            <h3 style="color: #E0E0E0; margin-bottom: 20px;">📄 Upload Resume</h3>
        """, unsafe_allow_html=True)
        
        # File uploader
        uploaded_file = st.file_uploader(
            "Choose a resume file",
            type=['pdf', 'docx'],
            help="Upload your resume in PDF or DOCX format",
            key="resume_uploader"
        )
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Job Description input
        st.markdown("""
        <div class="glass-card animate-fade-in-left" style="animation-delay: 0.2s;">
            <h3 style="color: #E0E0E0; margin-bottom: 20px;">🎯 Job Description</h3>
        """, unsafe_allow_html=True)
        
        jd_text = st.text_area(
            "Paste the job description here",
            height=200,
            help="Paste the job description to match against your resume",
            key="jd_input"
        )
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Analyze button
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            analyze_button = st.button(
                "🔍 Analyze Resume",
                use_container_width=True,
                type="primary",
                key="analyze_button"
            )
        
        if analyze_button:
            if uploaded_file is None:
                st.error("Please upload a resume file first!")
            else:
                with st.spinner("🔄 Analyzing your resume..."):
                    # Save uploaded file temporarily
                    with tempfile.NamedTemporaryFile(
                        delete=False, 
                        suffix=Path(uploaded_file.name).suffix
                    ) as tmp_file:
                        tmp_file.write(uploaded_file.getvalue())
                        tmp_path = Path(tmp_file.name)
                    
                    try:
                        # Store results in session state
                        st.session_state['analysis_results'] = self._analyze_resume(
                            tmp_path, jd_text
                        )
                        st.session_state['analysis_complete'] = True
                        
                        # Clean up temp file
                        tmp_path.unlink()
                        
                    except Exception as e:
                        st.error(f"Error analyzing resume: {str(e)}")
                        st.session_state['analysis_complete'] = False
        
        # Clear results button
        if st.session_state.get('analysis_complete', False):
            if st.button("🗑️ Clear Results", use_container_width=True):
                st.session_state['analysis_complete'] = False
                st.session_state['analysis_results'] = None
                st.rerun()
    
    def _render_results_section(self):
        """Render the results section (right side)"""
        if not st.session_state.get('analysis_complete', False):
            # Show placeholder
            st.markdown("""
            <div class="glass-card animate-fade-in-right" 
                 style="display: flex; align-items: center; justify-content: center; min-height: 400px;">
                <div style="text-align: center; color: #A0A0A0;">
                    <div style="font-size: 64px; margin-bottom: 20px;">📊</div>
                    <h3 style="color: #E0E0E0;">Your Analysis Will Appear Here</h3>
                    <p>Upload a resume and click "Analyze Resume" to get started</p>
                </div>
            </div>
            """, unsafe_allow_html=True)
            return
        
        results = st.session_state.get('analysis_results', {})
        if not results:
            return
        
        # ATS Score Section
        st.markdown('<div class="animate-fade-in-right">', unsafe_allow_html=True)
        with st.container():
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            
            col1, col2 = st.columns([1, 1])
            
            with col1:
                ats_score = results.get('ats_score', {})
                self.ui.create_ats_score_circle(
                    ats_score.overall_score if ats_score else 0,
                    ats_score.level if ats_score else "N/A"
                )
            
            with col2:
                if ats_score:
                    st.markdown("### Score Breakdown")
                    for category, score in ats_score.breakdown.items():
                        self.ui.create_progress_bar(category, score)
            
            st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Stats Grid
        st.markdown('<div class="animate-fade-in-up">', unsafe_allow_html=True)
        parsed_data = results.get('parsed_data', {})
        stats = self.resume_parser.get_resume_stats(parsed_data)
        self.ui.create_stats_grid(stats)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # JD Match Section
        if results.get('jd_match'):
            st.markdown('<div class="animate-fade-in-right">', unsafe_allow_html=True)
            with st.container():
                st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                
                jd_match = results['jd_match']
                
                col1, col2 = st.columns([1, 1])
                
                with col1:
                    self.ui.create_match_gauge(jd_match.get('match_percentage', 0))
                
                with col2:
                    st.markdown("### Skills Analysis")
                    
                    # Matching skills
                    matching = jd_match.get('matching_skills', [])
                    self.ui.create_skill_tags(
                        matching[:10], 
                        f"✅ Matching Skills ({len(matching)})",
                        "default"
                    )
                    
                    # Missing skills
                    missing = jd_match.get('missing_skills', [])
                    self.ui.create_skill_tags(
                        missing[:10],
                        f"❌ Missing Skills ({len(missing)})",
                        "missing"
                    )
                
                # Section similarity
                if jd_match.get('section_scores'):
                    st.markdown("### Section-wise Match")
                    self.ui.create_section_similarity_chart(
                        jd_match['section_scores']
                    )
                
                st.markdown('</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Contact Information
        if parsed_data.get('contact_info'):
            st.markdown('<div class="animate-fade-in-up">', unsafe_allow_html=True)
            with st.container():
                st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                self.ui.create_contact_info_badges(parsed_data['contact_info'])
                st.markdown('</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Insights Section
        insights = results.get('insights', {})
        if insights:
            st.markdown('<div class="animate-fade-in-up">', unsafe_allow_html=True)
            with st.container():
                st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                
                st.markdown("### 📊 Resume Insights")
                
                # Experience estimation
                exp = insights.get('experience_estimation', {})
                if exp.get('estimated_years'):
                    st.markdown(f"""
                    <div class="info-box">
                        <strong>Estimated Experience:</strong> 
                        {exp['estimated_years']} years 
                        <span class="badge badge-primary">Confidence: {exp.get('confidence', 'N/A')}</span>
                    </div>
                    """, unsafe_allow_html=True)
                
                # Action verb analysis
                verb_analysis = insights.get('action_verb_analysis', {})
                if verb_analysis:
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric(
                            "Action Verbs Used",
                            verb_analysis.get('total_action_verbs', 0)
                        )
                    with col2:
                        st.metric(
                            "Verb Diversity",
                            f"{verb_analysis.get('verb_diversity', 0)}%"
                        )
                
                # Readability
                readability = insights.get('readability', {})
                if readability:
                    st.markdown("### Readability Metrics")
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Avg Sentence Length", readability.get('avg_sentence_length', 0))
                    with col2:
                        st.metric("Readability Score", f"{readability.get('readability_score', 0)}%")
                    with col3:
                        st.metric("Word Count", readability.get('word_count', 0))
                
                st.markdown('</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Recommendations
        if ats_score and ats_score.recommendations:
            st.markdown('<div class="animate-fade-in-up">', unsafe_allow_html=True)
            with st.container():
                st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                self.ui.create_recommendations_list(ats_score.recommendations)
                st.markdown('</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
    
    def _analyze_resume(self, file_path: Path, jd_text: Optional[str] = None) -> dict:
        """
        Perform complete resume analysis
        
        Args:
            file_path: Path to resume file
            jd_text: Job description text (optional)
            
        Returns:
            Dictionary containing all analysis results
        """
        # Extract text
        text, error = self.text_extractor.extract(file_path)
        if error:
            raise Exception(f"Text extraction failed: {error}")
        
        # Parse resume
        parsed_data = self.resume_parser.parse(text)
        
        # ATS Scoring
        ats_score = self.ats_scorer.score_resume(text)
        
        # Generate insights
        insights = self.insights_generator.generate_insights(parsed_data)
        
        results = {
            'parsed_data': parsed_data,
            'ats_score': ats_score,
            'insights': insights,
            'metadata': self.text_extractor.extract_metadata(file_path)
        }
        
        # JD Matching (if JD provided)
        if jd_text and jd_text.strip():
            jd_match = self.jd_matcher.match(text, jd_text)
            results['jd_match'] = jd_match
        
        # Simulate processing time for dramatic effect
        time.sleep(1)
        
        return results