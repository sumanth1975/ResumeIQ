"""
ResumeIQ - UI Components
Reusable UI components for the dashboard
"""

import streamlit as st
from typing import Dict, List, Any, Optional
import plotly.graph_objects as go
import plotly.express as px
from config.settings import ui_config, app_config

class UIComponents:
    """Reusable UI components for ResumeIQ"""
    
    @staticmethod
    def create_ats_score_circle(score: float, level: str):
        """Create animated ATS score circle"""
        color = UIComponents._get_score_color(score)
        
        html = f"""
        <div class="ats-score-circle animate-fade-in-up" style="margin: 20px auto;">
            <div class="ats-score-inner">
                <div class="ats-score-value" style="background: {color}; 
                     -webkit-background-clip: text; 
                     -webkit-text-fill-color: transparent;">
                    {score}
                </div>
                <div class="ats-score-label">{level}</div>
            </div>
        </div>
        """
        st.markdown(html, unsafe_allow_html=True)
    
    @staticmethod
    def create_progress_bar(label: str, value: float, max_value: float = 100):
        """Create animated progress bar with label"""
        percentage = (value / max_value) * 100
        color = UIComponents._get_progress_color(percentage)
        
        html = f"""
        <div style="margin: 10px 0;">
            <div style="display: flex; justify-content: space-between; margin-bottom: 5px;">
                <span style="color: #E0E0E0; font-size: 14px;">{label}</span>
                <span style="color: {color}; font-weight: 600; font-size: 14px;">{value}%</span>
            </div>
            <div class="progress-container">
                <div class="progress-bar" style="width: {percentage}%; background: {color};"></div>
            </div>
        </div>
        """
        st.markdown(html, unsafe_allow_html=True)
    
    @staticmethod
    def create_skill_tags(skills: List[str], title: str = "Skills", 
                          variant: str = "default"):
        """Create skill tag badges"""
        tag_class = "skill-tag" if variant == "default" else "skill-tag missing"
        
        st.markdown(f"**{title}**")
        tags_html = ""
        for skill in skills:
            tags_html += f'<span class="{tag_class}">{skill}</span>'
        
        st.markdown(tags_html, unsafe_allow_html=True)
    
    @staticmethod
    def create_score_breakdown_chart(breakdown: Dict[str, float]):
        """Create radar chart for score breakdown"""
        categories = list(breakdown.keys())
        values = list(breakdown.values())
        
        fig = go.Figure(data=go.Scatterpolar(
            r=values + [values[0]],
            theta=categories + [categories[0]],
            fill='toself',
            fillcolor='rgba(108, 99, 255, 0.3)',
            line=dict(color='#6C63FF', width=2),
            name='ATS Score'
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100],
                    color='#E0E0E0'
                ),
                angularaxis=dict(
                    color='#E0E0E0'
                ),
                bgcolor='rgba(0,0,0,0)'
            ),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            showlegend=False,
            margin=dict(l=40, r=40, t=40, b=40),
            height=ui_config.CHART_HEIGHT
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    @staticmethod
    def create_match_gauge(match_percentage: float):
        """Create semi-circular gauge for match percentage"""
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=match_percentage,
            title={'text': "Match Score", 'font': {'color': '#E0E0E0', 'size': 20}},
            number={'font': {'color': '#6C63FF', 'size': 48}},
            gauge={
                'axis': {'range': [0, 100], 'tickcolor': '#E0E0E0'},
                'bar': {'color': UIComponents._get_score_color(match_percentage)},
                'bgcolor': 'rgba(255,255,255,0.05)',
                'borderwidth': 0,
                'steps': [
                    {'range': [0, 50], 'color': 'rgba(235, 87, 87, 0.2)'},
                    {'range': [50, 75], 'color': 'rgba(242, 153, 74, 0.2)'},
                    {'range': [75, 100], 'color': 'rgba(0, 242, 254, 0.2)'}
                ]
            }
        ))
        
        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            height=250,
            margin=dict(l=20, r=20, t=30, b=20)
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    @staticmethod
    def create_section_similarity_chart(section_scores: Dict[str, float]):
        """Create bar chart for section-wise similarity"""
        if not section_scores:
            return
        
        sections = list(section_scores.keys())
        scores = list(section_scores.values())
        
        fig = go.Figure(data=[
            go.Bar(
                x=scores,
                y=sections,
                orientation='h',
                marker=dict(
                    color=scores,
                    colorscale=[[0, '#4A00E0'], [1, '#6C63FF']],
                    showscale=False
                ),
                text=[f"{s}%" for s in scores],
                textposition='outside',
                textfont=dict(color='#E0E0E0')
            )
        ])
        
        fig.update_layout(
            xaxis=dict(
                range=[0, 100],
                title="Similarity %",
                color='#E0E0E0',
                gridcolor='rgba(255,255,255,0.1)'
            ),
            yaxis=dict(
                title=None,
                color='#E0E0E0'
            ),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            height=ui_config.CHART_HEIGHT,
            margin=dict(l=20, r=40, t=20, b=20)
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    @staticmethod
    def create_recommendations_list(recommendations: List[str]):
        """Create styled recommendations list"""
        st.markdown("### 💡 Improvement Recommendations")
        
        for rec in recommendations:
            st.markdown(f"""
            <div class="recommendation-card animate-fade-in-up">
                <span style="font-size: 16px;">{rec}</span>
            </div>
            """, unsafe_allow_html=True)
    
    @staticmethod
    def create_stats_grid(stats: Dict[str, Any]):
        """Create statistics grid"""
        cols = st.columns(4)
        
        stats_items = [
            ("📝 Word Count", stats.get('word_count', 0)),
            ("📑 Sections", stats.get('section_count', 0)),
            ("🔧 Skills", stats.get('skill_count', 0)),
            ("📌 Bullets", stats.get('bullet_points_count', 0))
        ]
        
        for idx, (label, value) in enumerate(stats_items):
            with cols[idx]:
                st.markdown(f"""
                <div class="score-card">
                    <div class="score-value">{value}</div>
                    <div class="score-label">{label}</div>
                </div>
                """, unsafe_allow_html=True)
    
    @staticmethod
    def create_contact_info_badges(contact_info: Dict[str, Optional[str]]):
        """Create contact information badges"""
        st.markdown("### 📞 Contact Information")
        
        cols = st.columns(4)
        contact_items = [
            ("✉️ Email", contact_info.get('email')),
            ("📱 Phone", contact_info.get('phone')),
            ("💼 LinkedIn", contact_info.get('linkedin')),
            ("🐙 GitHub", contact_info.get('github'))
        ]
        
        for idx, (label, value) in enumerate(contact_items):
            with cols[idx]:
                if value:
                    st.markdown(f"""
                    <div style="text-align: center; padding: 10px;">
                        <span class="badge badge-success">{label}</span>
                        <div style="color: #E0E0E0; font-size: 12px; margin-top: 5px;">
                            {value[:30]}{'...' if len(str(value)) > 30 else ''}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div style="text-align: center; padding: 10px;">
                        <span class="badge badge-warning">{label}</span>
                        <div style="color: #A0A0A0; font-size: 12px; margin-top: 5px;">
                            Missing
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
    
    @staticmethod
    def create_hero_section():
        """Create animated hero section"""
        st.markdown("""
        <div style="text-align: center; padding: 40px 0; animation: fadeInUp 1s ease-out;">
            <h1 style="font-size: 48px; font-weight: 800; margin-bottom: 10px;
                       background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                       -webkit-background-clip: text;
                       -webkit-text-fill-color: transparent;">
                🚀 ResumeIQ
            </h1>
            <p style="font-size: 20px; color: #E0E0E0; margin-bottom: 10px;">
                AI-Powered Resume Analyzer & Job Matcher
            </p>
            <p style="color: #A0A0A0; font-size: 14px;">
                Optimize your resume for ATS • Match with job descriptions • Get actionable insights
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def _get_score_color(score: float) -> str:
        """Get color based on score"""
        if score >= 85:
            return "linear-gradient(135deg, #00F2FE 0%, #4FACFE 100%)"
        elif score >= 70:
            return "linear-gradient(135deg, #667eea 0%, #764ba2 100%)"
        elif score >= 50:
            return "linear-gradient(135deg, #F2994A 0%, #F2C94C 100%)"
        else:
            return "linear-gradient(135deg, #EB5757 0%, #F2994A 100%)"
    
    @staticmethod
    def _get_progress_color(percentage: float) -> str:
        """Get color for progress bar"""
        if percentage >= 75:
            return "#00F2FE"
        elif percentage >= 50:
            return "#6C63FF"
        elif percentage >= 25:
            return "#F2994A"
        else:
            return "#EB5757"