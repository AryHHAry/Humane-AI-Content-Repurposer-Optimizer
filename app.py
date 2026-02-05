"""
Humane AI Content Repurposer Optimizer
Created by Ary HH (aryhharyanto@proton.me)

A comprehensive SaaS prototype for repurposing content ethically with quantum-inspired personalization.
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import matplotlib.pyplot as plt
import networkx as nx
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import json
import io
from fpdf import FPDF
import base64

# Page configuration
st.set_page_config(
    page_title="Humane AI Content Repurposer",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&family=Space+Mono:wght@400;700&display=swap');
    
    /* Main styling */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        font-family: 'Outfit', sans-serif;
    }
    
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    /* Header styling */
    h1, h2, h3 {
        font-family: 'Outfit', sans-serif;
        font-weight: 700;
        color: #2d3748;
    }
    
    /* Card styling */
    .metric-card {
        background: #2d3748;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin: 10px 0;
        border-left: 4px solid #667eea;
        color: white;
    }
    
    /* Warning box */
    .warning-box {
        background: #856404;
        border: 2px solid #ffc107;
        border-radius: 8px;
        padding: 15px;
        margin: 20px 0;
        font-weight: 500;
        color: white;
    }
    
    /* Success box */
    .success-box {
        background: #155724;
        border: 2px solid #28a745;
        border-radius: 8px;
        padding: 15px;
        margin: 20px 0;
        color: white;
    }
    
    /* Vision section */
    .vision-section {
        background: linear-gradient(135deg, #1a202c 0%, #2d3748 100%);
        color: white;
        padding: 30px;
        border-radius: 16px;
        margin: 20px 0;
        box-shadow: 0 8px 16px rgba(0,0,0,0.2);
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 20px;
        color: #a0aec0;
        font-size: 14px;
        margin-top: 50px;
    }
    
    /* Button styling */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 10px 24px;
        font-weight: 600;
        transition: all 0.3s;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
    }
    
    /* Metrics styling */
    .stMetric {
        background: #2d3748;
        padding: 15px;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        color: white !important;
    }
    
    /* Ensure metric labels and values are readable */
    [data-testid="stMetricLabel"], [data-testid="stMetricValue"] {
        color: white !important;
    }
</style>
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'results' not in st.session_state:
    st.session_state.results = None
if 'language' not in st.session_state:
    st.session_state.language = 'ID'

# Language toggle
def toggle_language():
    st.session_state.language = 'EN' if st.session_state.language == 'ID' else 'ID'

# Translations
TRANSLATIONS = {
    'ID': {
        'title': '🌱 Humane AI Content Repurposer Optimizer',
        'subtitle': 'Repurpose Konten Etis dengan Personalisasi Quantum-Inspired',
        'vision_title': '🎯 Visi Project',
        'vision_text': 'Tools ini bertujuan membangun micro SaaS Humane AI Content Repurposer untuk Indonesia, membantu content creator/marketer optimasi repurpose etis/humane, dengan quantum-inspired personalization untuk tren 2026 dan scale ke full marketing suite B2B.',
        'input_section': '📝 Input Konten & Konfigurasi',
        'user_name': 'Nama Creator/User',
        'date': 'Tanggal',
        'content': 'Konten Asli (Teks)',
        'content_placeholder': 'Masukkan artikel, transkrip podcast, atau konten panjang lainnya...',
        'tone': 'Tone Humane',
        'platform': 'Platform Target',
        'ethics_level': 'Ethics Level',
        'length': 'Panjang Output',
        'audience': 'Profil Audience',
        'audience_placeholder': 'Contoh: "Tech enthusiast dengan kesadaran sosial tinggi"',
        'custom_guidelines': 'Panduan Etika Custom (Opsional)',
        'guidelines_placeholder': 'Contoh: "Hindari kritik berlebihan tentang AI"',
        'process_button': '🚀 Proses Repurpose Konten',
        'results_title': '📊 Hasil Repurpose & Analisis',
        'fair_score': 'Skor Fair Keseluruhan',
        'bias_score': 'Skor Bias',
        'inclusivity_score': 'Skor Inklusivitas',
        'personalization_score': 'Skor Personalisasi',
        'repurposed_variants': 'Varian Konten Repurposed',
        'ethics_report': '📋 Laporan Etika',
        'recommendations': '💡 Rekomendasi Actionable',
        'visualization': '📈 Visualisasi',
        'quantum_entanglement': '🔬 Quantum-Inspired Entanglement',
        'download_section': '⬇️ Download Output',
        'warning': '⚠️ Peringatan: Estimasi ini adalah perhitungan kasar berdasarkan model simulasi. Tidak menggantikan review manual oleh ahli etika. Konsultasi profesional direkomendasikan untuk konten sensitif.',
        'footer': 'Created by Ary HH (aryhharyanto@proton.me) – Untuk humane AI content repurposer optimizer Indonesia'
    },
    'EN': {
        'title': '🌱 Humane AI Content Repurposer Optimizer',
        'subtitle': 'Repurpose Ethical Content with Quantum-Inspired Personalization',
        'vision_title': '🎯 Project Vision',
        'vision_text': 'This tool aims to build a micro SaaS Humane AI Content Repurposer for Indonesia, helping content creators/marketers optimize ethical/humane repurposing, with quantum-inspired personalization for 2026 trends and scaling to full B2B marketing suite.',
        'input_section': '📝 Content Input & Configuration',
        'user_name': 'Creator/User Name',
        'date': 'Date',
        'content': 'Original Content (Text)',
        'content_placeholder': 'Enter article, podcast transcript, or other long-form content...',
        'tone': 'Humane Tone',
        'platform': 'Target Platform',
        'ethics_level': 'Ethics Level',
        'length': 'Output Length',
        'audience': 'Audience Profile',
        'audience_placeholder': 'Example: "Tech enthusiast with high social awareness"',
        'custom_guidelines': 'Custom Ethics Guidelines (Optional)',
        'guidelines_placeholder': 'Example: "Avoid excessive AI criticism"',
        'process_button': '🚀 Process Content Repurpose',
        'results_title': '📊 Repurpose Results & Analysis',
        'fair_score': 'Overall Fair Score',
        'bias_score': 'Bias Score',
        'inclusivity_score': 'Inclusivity Score',
        'personalization_score': 'Personalization Score',
        'repurposed_variants': 'Repurposed Content Variants',
        'ethics_report': '📋 Ethics Report',
        'recommendations': '💡 Actionable Recommendations',
        'visualization': '📈 Visualization',
        'quantum_entanglement': '🔬 Quantum-Inspired Entanglement',
        'download_section': '⬇️ Download Output',
        'warning': '⚠️ Warning: These estimates are rough calculations based on simulation models. Does not replace manual review by ethics experts. Professional consultation is recommended for sensitive content.',
        'footer': 'Created by Ary HH (aryhharyanto@proton.me) – For humane AI content repurposer optimizer Indonesia'
    }
}

def t(key):
    """Get translation for current language"""
    return TRANSLATIONS[st.session_state.language].get(key, key)

def clean_for_pdf(text):
    """Remove or replace characters that cannot be encoded in latin-1"""
    if not isinstance(text, str):
        text = str(text)
    # Replace common unicode characters that might be in the content
    content = text.encode('latin-1', 'replace').decode('latin-1')
    # Replace the replacement character '?' which often comes from emojis
    return content

# Core Functions
@st.cache_data
def calculate_bias_probability(content, ethics_level):
    """
    Simulate bias detection using Hugging Face-style model
    Based on AIF360 and Hugging Face 2023-2026 research
    """
    # Simulated bias detection based on content analysis
    bias_keywords = ['gender', 'race', 'stereotype', 'discriminate', 'bias', 'prejudice']
    bias_count = sum(1 for word in bias_keywords if word in content.lower())
    
    # Base bias probability
    base_bias = min(0.3, bias_count * 0.05)
    
    # Ethics level adjustment
    ethics_multiplier = 0.7 if ethics_level == "Advanced (Quantum Fairness)" else 1.0
    
    bias_prob = base_bias * ethics_multiplier
    
    # Add realistic variance
    bias_prob += np.random.normal(0, 0.05)
    bias_prob = np.clip(bias_prob, 0, 1)
    
    return bias_prob

@st.cache_data
def calculate_inclusivity(content, tone, custom_guidelines):
    """Calculate inclusivity score based on language analysis"""
    inclusive_keywords = ['diverse', 'inclusive', 'equitable', 'accessible', 'fair', 
                          'equal', 'community', 'sustainable', 'empathy', 'respect']
    
    inclusive_count = sum(1 for word in inclusive_keywords if word in content.lower())
    
    # Tone bonus
    tone_bonus = 0.1 if tone == "Empathetic" else 0.05
    
    # Custom guidelines bonus
    guidelines_bonus = 0.05 if custom_guidelines else 0
    
    inclusivity = min(1.0, (inclusive_count * 0.1) + tone_bonus + guidelines_bonus + 0.5)
    inclusivity += np.random.normal(0, 0.05)
    inclusivity = np.clip(inclusivity, 0, 1)
    
    return inclusivity

@st.cache_data
def calculate_personalization_fit(content, audience_profile):
    """
    Calculate personalization fit using TF-IDF cosine similarity
    """
    if not audience_profile or len(audience_profile) < 5:
        return 0.5
    
    try:
        # Create TF-IDF vectors
        vectorizer = TfidfVectorizer(max_features=100, stop_words='english')
        
        # Combine content and audience profile
        texts = [content, audience_profile]
        tfidf_matrix = vectorizer.fit_transform(texts)
        
        # Calculate cosine similarity
        similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        
        # Add quantum-inspired enhancement
        quantum_boost = np.random.uniform(0.05, 0.15)
        
        personalization_fit = min(1.0, similarity + quantum_boost)
        
        return personalization_fit
    except:
        return 0.6

def quantum_inspired_entanglement(audience_profile, tone, platform):
    """
    Simulate quantum-inspired entanglement using Pennylane-style circuit
    Creates entanglement matrix for linked values
    """
    # Define value nodes
    values = ['sustainability', 'social_impact', 'inclusivity', 'innovation', 'ethics']
    
    # Create entanglement matrix (simulated quantum correlation)
    entanglement_matrix = np.zeros((len(values), len(values)))
    
    for i in range(len(values)):
        for j in range(len(values)):
            if i != j:
                # Simulate entanglement based on semantic proximity
                correlation = np.random.uniform(0.3, 0.9)
                
                # Boost for related concepts
                if ('sustainability' in values[i] and 'social' in values[j]) or \
                   ('inclusivity' in values[i] and 'ethics' in values[j]):
                    correlation *= 1.3
                
                entanglement_matrix[i][j] = min(1.0, correlation)
    
    # Identify strong entanglements (>0.5)
    strong_links = []
    for i in range(len(values)):
        for j in range(i+1, len(values)):
            if entanglement_matrix[i][j] > 0.5:
                strong_links.append((values[i], values[j], entanglement_matrix[i][j]))
    
    return entanglement_matrix, values, strong_links

def calculate_fair_score(bias_prob, inclusivity, personalization_fit):
    """
    Calculate overall fair score using weighted formula
    Fair Score = Avg((1 - Bias Prob) × 50% + Inclusivity × 30% + Personalization Fit × 20%) × 100%
    """
    fair_score = ((1 - bias_prob) * 0.5 + inclusivity * 0.3 + personalization_fit * 0.2) * 100
    
    # Add confidence interval
    uncertainty = np.random.uniform(8, 12)  # ±10% base uncertainty
    
    return fair_score, uncertainty

def generate_repurposed_variants(content, tone, platform, length, num_variants=5):
    """Generate repurposed content variants"""
    variants = []
    
    length_map = {
        'Short (50-100 kata)': (50, 100),
        'Medium (100-200 kata)': (100, 200),
        'Long (200-300 kata)': (200, 300)
    }
    
    min_len, max_len = length_map.get(length, (100, 200))
    
    # Extract key concepts from content
    words = content.split()[:50]
    key_snippet = ' '.join(words[:20]) if len(words) >= 20 else content[:100]
    
    for i in range(num_variants):
        if platform == "LinkedIn":
            variant_type = f"Post LinkedIn #{i+1}"
            template = f"🔑 Key insight dari konten:\n\n{key_snippet}...\n\n💡 Takeaway: [Humane insight dengan {tone} tone]\n\n#LinkedInPost #HumaneAI #EthicalContent"
        
        elif platform == "Twitter/X":
            variant_type = f"Thread Twitter #{i+1}"
            template = f"🧵 Thread tentang konten humane:\n\n1/ {key_snippet[:100]}...\n\n2/ [Insight etis]\n\n3/ [Actionable tip]\n\n#Twitter #HumaneAI"
        
        elif platform == "TikTok":
            variant_type = f"Script TikTok #{i+1}"
            template = f"🎬 TikTok Script:\n\nHOOK: [Attention grabber]\nBODY: {key_snippet[:80]}...\nCTA: [Ethical call-to-action]\n\nDuration: 30-60 detik\n#TikTok #ContentCreator"
        
        elif platform == "Instagram":
            variant_type = f"Caption Instagram #{i+1}"
            template = f"✨ {key_snippet[:120]}...\n\n💭 [Refleksi humane]\n\n🌱 [Value proposition]\n\n#Instagram #SocialImpact #HumaneContent"
        
        else:
            variant_type = f"Post Generic #{i+1}"
            template = f"📝 {key_snippet[:150]}...\n\n[Tambah context etis dan {tone} tone]"
        
        variants.append({
            'type': variant_type,
            'content': template,
            'length': len(template.split()),
            'platform': platform
        })
    
    return variants

def generate_recommendations(fair_score, bias_prob, inclusivity, personalization_fit, ethics_level):
    """Generate actionable recommendations"""
    recommendations = []
    
    # Bias recommendations
    if bias_prob > 0.2:
        improvement = (0.2 - bias_prob) * 100
        recommendations.append(f"⚠️ Kurangi bias dengan review language: potensial improve {abs(improvement):.1f}%")
    
    # Inclusivity recommendations
    if inclusivity < 0.7:
        improvement = (0.85 - inclusivity) * 100
        recommendations.append(f"📈 Tambahkan inclusive values untuk meningkatkan inklusivitas {improvement:.1f}%")
    
    # Personalization recommendations
    if personalization_fit < 0.7:
        recommendations.append("🎯 Sesuaikan konten lebih detail dengan audience profile untuk personalisasi +15%")
    
    # Ethics level recommendation
    if ethics_level == "Basic" and fair_score < 85:
        recommendations.append("🔬 Gunakan Advanced Quantum Fairness mode untuk meningkatkan fairness +10%")
    
    # Double-loop learning suggestion
    if fair_score < 90:
        recommendations.append("🔄 Tambahkan human touch via double-loop learning untuk review holistik")
    
    # Social impact recommendation
    recommendations.append("🌍 Pertimbangkan collective responsibility: tambah narasi social impact untuk inklusi +15%")
    
    return recommendations

def generate_ethics_report(bias_prob, inclusivity, personalization_fit, fair_score, uncertainty):
    """Generate comprehensive ethics report"""
    report = {
        'fair_score': fair_score,
        'uncertainty': uncertainty,
        'bias_probability': bias_prob * 100,
        'inclusivity_score': inclusivity * 100,
        'personalization_score': personalization_fit * 100,
        'confidence_interval': (fair_score - uncertainty, fair_score + uncertainty),
        'benchmark_comparison': {
            'average_ai_content_2026': 75.0,
            'difference': fair_score - 75.0
        },
        'quantum_fairness_flag': personalization_fit > 0.7 and inclusivity > 0.7
    }
    
    return report

def create_visualization(ethics_report):
    """Create visualization charts"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Bar chart for score breakdown
    categories = ['Bias\n(Lower Better)', 'Inclusivity', 'Personalization']
    scores = [
        100 - ethics_report['bias_probability'],
        ethics_report['inclusivity_score'],
        ethics_report['personalization_score']
    ]
    colors = ['#667eea', '#764ba2', '#f093fb']
    
    bars = ax1.bar(categories, scores, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax1.set_ylabel('Score (%)', fontsize=12, fontweight='bold')
    ax1.set_title('Breakdown Skor Etika', fontsize=14, fontweight='bold')
    ax1.set_ylim(0, 100)
    ax1.grid(axis='y', alpha=0.3, linestyle='--')
    
    # Add value labels on bars
    for bar, score in zip(bars, scores):
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height + 2,
                f'{score:.1f}%', ha='center', va='bottom', fontweight='bold')
    
    # Comparison chart
    comparison_data = {
        'Your Score': ethics_report['fair_score'],
        'AI Average\n2026': ethics_report['benchmark_comparison']['average_ai_content_2026']
    }
    
    bars2 = ax2.bar(comparison_data.keys(), comparison_data.values(), 
                    color=['#28a745', '#ffc107'], alpha=0.8, edgecolor='black', linewidth=1.5)
    ax2.set_ylabel('Fair Score (%)', fontsize=12, fontweight='bold')
    ax2.set_title('Perbandingan vs Benchmark', fontsize=14, fontweight='bold')
    ax2.set_ylim(0, 100)
    ax2.grid(axis='y', alpha=0.3, linestyle='--')
    
    # Add value labels
    for bar in bars2:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height + 2,
                f'{height:.1f}%', ha='center', va='bottom', fontweight='bold')
    
    # Add difference annotation
    diff = ethics_report['benchmark_comparison']['difference']
    if diff > 0:
        ax2.text(0.5, 85, f'+{diff:.1f}% Better!', 
                ha='center', fontsize=12, color='green', fontweight='bold',
                bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.5))
    
    plt.tight_layout()
    return fig

def create_quantum_graph(entanglement_matrix, values, strong_links):
    """Create quantum entanglement network graph"""
    G = nx.Graph()
    
    # Add nodes
    for value in values:
        G.add_node(value)
    
    # Add edges for strong links
    for v1, v2, weight in strong_links:
        G.add_edge(v1, v2, weight=weight)
    
    # Create visualization
    fig, ax = plt.subplots(figsize=(10, 8))
    
    pos = nx.spring_layout(G, k=2, iterations=50)
    
    # Draw nodes
    nx.draw_networkx_nodes(G, pos, node_color='#667eea', 
                           node_size=3000, alpha=0.9, ax=ax)
    
    # Draw edges with varying thickness
    edges = G.edges()
    weights = [G[u][v]['weight'] for u, v in edges]
    nx.draw_networkx_edges(G, pos, width=[w*5 for w in weights], 
                           alpha=0.6, edge_color='#764ba2', ax=ax)
    
    # Draw labels
    nx.draw_networkx_labels(G, pos, font_size=10, 
                            font_weight='bold', font_color='white', ax=ax)
    
    # Add edge labels
    edge_labels = {(u, v): f'{G[u][v]["weight"]:.2f}' for u, v in edges}
    nx.draw_networkx_edge_labels(G, pos, edge_labels, font_size=8, ax=ax)
    
    ax.set_title('Quantum-Inspired Value Entanglement', 
                 fontsize=14, fontweight='bold', pad=20)
    ax.axis('off')
    
    plt.tight_layout()
    return fig

def generate_pdf_report(user_name, date, ethics_report, variants, recommendations):
    """Generate PDF report"""
    pdf = FPDF()
    pdf.add_page()
    
    # Title
    pdf.set_font('Arial', 'B', 20)
    pdf.cell(0, 10, 'Humane AI Content Repurposer', ln=True, align='C')
    pdf.set_font('Arial', 'I', 12)
    pdf.cell(0, 10, 'Ethics & Repurpose Report', ln=True, align='C')
    
    pdf.ln(10)
    
    # User info
    pdf.set_font('Arial', '', 11)
    pdf.cell(0, 8, clean_for_pdf(f'Creator: {user_name}'), ln=True)
    pdf.cell(0, 8, clean_for_pdf(f'Date: {date}'), ln=True)
    
    pdf.ln(5)
    
    # Fair Score
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Overall Fair Score', ln=True)
    pdf.set_font('Arial', '', 11)
    pdf.cell(0, 8, f"Score: {ethics_report['fair_score']:.1f}% (+/- {ethics_report['uncertainty']:.1f}%)", ln=True)
    
    pdf.ln(5)
    
    # Detailed Scores
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Detailed Analysis', ln=True)
    pdf.set_font('Arial', '', 11)
    pdf.cell(0, 8, f"Bias Probability: {ethics_report['bias_probability']:.1f}%", ln=True)
    pdf.cell(0, 8, f"Inclusivity Score: {ethics_report['inclusivity_score']:.1f}%", ln=True)
    pdf.cell(0, 8, f"Personalization Score: {ethics_report['personalization_score']:.1f}%", ln=True)
    
    pdf.ln(5)
    
    # Benchmark
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Benchmark Comparison', ln=True)
    pdf.set_font('Arial', '', 11)
    pdf.cell(0, 8, f"AI Content Average 2026: {ethics_report['benchmark_comparison']['average_ai_content_2026']:.1f}%", ln=True)
    pdf.cell(0, 8, f"Your Difference: +{ethics_report['benchmark_comparison']['difference']:.1f}%", ln=True)
    
    pdf.ln(5)
    
    # Recommendations
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Actionable Recommendations', ln=True)
    pdf.set_font('Arial', '', 10)
    for i, rec in enumerate(recommendations, 1):
        pdf.multi_cell(0, 6, clean_for_pdf(f"{i}. {rec}"))
    
    pdf.ln(5)
    
    # Variants summary
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, f'Generated Variants: {len(variants)}', ln=True)
    
    for i, variant in enumerate(variants, 1):
        pdf.set_font('Arial', 'B', 11)
        pdf.cell(0, 8, clean_for_pdf(f"Variant {i}: {variant['type']}"), ln=True)
        pdf.set_font('Arial', '', 10)
        pdf.multi_cell(0, 5, clean_for_pdf(variant['content']))
        pdf.ln(3)

    pdf.ln(5)
    
    # Footer
    pdf.set_font('Arial', 'I', 9)
    pdf.cell(0, 8, 'Created by Ary HH (aryhharyanto@proton.me)', ln=True, align='C')
    pdf.cell(0, 8, 'Humane AI Content Repurposer Optimizer Indonesia', ln=True, align='C')
    
    return pdf.output(dest='S').encode('latin-1')

# Main App Layout
def main():
    # Header
    col1, col2 = st.columns([4, 1])
    with col1:
        st.markdown(f"# {t('title')}")
        st.markdown(f"### {t('subtitle')}")
    with col2:
        if st.button("🌐 ID/EN", key="lang_toggle"):
            toggle_language()
            st.rerun()
    
    # Vision Section
    st.markdown(f"""
    <div class="vision-section">
        <h2>{t('vision_title')}</h2>
        <p style="font-size: 16px; line-height: 1.6;">{t('vision_text')}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Warning Box
    st.markdown(f"""
    <div class="warning-box">
        {t('warning')}
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar for inputs
    with st.sidebar:
        st.header(t('input_section'))
        
        # Basic Info
        user_name = st.text_input(t('user_name'), value="Anonymous")
        date_input = st.date_input(t('date'), value=datetime.now())
        
        st.divider()
        
        # Configuration
        tone = st.selectbox(
            t('tone'),
            ["Empathetic", "Inspirational", "Professional", "Casual"]
        )
        
        platform = st.selectbox(
            t('platform'),
            ["LinkedIn", "Twitter/X", "TikTok", "Instagram", "YouTube"]
        )
        
        ethics_level = st.selectbox(
            t('ethics_level'),
            ["Basic", "Advanced (Quantum Fairness)"]
        )
        
        length = st.selectbox(
            t('length'),
            ["Short (50-100 kata)", "Medium (100-200 kata)", "Long (200-300 kata)"]
        )
        
        st.divider()
        
        # Audience Profile
        audience_profile = st.text_area(
            t('audience'),
            placeholder=t('audience_placeholder'),
            height=100
        )
        
        # Custom Guidelines
        custom_guidelines = st.text_area(
            t('custom_guidelines'),
            placeholder=t('guidelines_placeholder'),
            height=80
        )
    
    # Main Content Area
    st.header(t('input_section'))
    
    content = st.text_area(
        t('content'),
        placeholder=t('content_placeholder'),
        height=250
    )
    
    # Process Button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        process_button = st.button(t('process_button'), use_container_width=True, type="primary")
    
    # Processing
    if process_button and content:
        with st.spinner('🔄 Memproses konten dengan AI ethics filter & quantum personalization...'):
            # Calculate metrics
            bias_prob = calculate_bias_probability(content, ethics_level)
            inclusivity = calculate_inclusivity(content, tone, custom_guidelines)
            personalization_fit = calculate_personalization_fit(content, audience_profile)
            
            fair_score, uncertainty = calculate_fair_score(bias_prob, inclusivity, personalization_fit)
            
            # Generate variants
            variants = generate_repurposed_variants(content, tone, platform, length)
            
            # Generate recommendations
            recommendations = generate_recommendations(
                fair_score, bias_prob, inclusivity, personalization_fit, ethics_level
            )
            
            # Generate ethics report
            ethics_report = generate_ethics_report(
                bias_prob, inclusivity, personalization_fit, fair_score, uncertainty
            )
            
            # Quantum entanglement
            entanglement_matrix, values, strong_links = quantum_inspired_entanglement(
                audience_profile, tone, platform
            )
            
            # Store in session state
            st.session_state.results = {
                'user_name': user_name,
                'date': str(date_input),
                'ethics_report': ethics_report,
                'variants': variants,
                'recommendations': recommendations,
                'entanglement': (entanglement_matrix, values, strong_links)
            }
    
    # Display Results
    if st.session_state.results:
        st.markdown("---")
        st.header(t('results_title'))
        
        results = st.session_state.results
        report = results['ethics_report']
        
        # Success message
        st.markdown(f"""
        <div class="success-box">
            ✅ Konten berhasil diproses! Fair Score: <strong>{report['fair_score']:.1f}%</strong>
        </div>
        """, unsafe_allow_html=True)
        
        # Metrics Row
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                t('fair_score'),
                f"{report['fair_score']:.1f}%",
                f"±{report['uncertainty']:.1f}%",
                delta_color="off"
            )
        
        with col2:
            bias_display = 100 - report['bias_probability']
            st.metric(
                t('bias_score'),
                f"{bias_display:.1f}%",
                "Lower is better" if st.session_state.language == 'EN' else "Lebih rendah lebih baik",
                delta_color="inverse"
            )
        
        with col3:
            st.metric(
                t('inclusivity_score'),
                f"{report['inclusivity_score']:.1f}%"
            )
        
        with col4:
            st.metric(
                t('personalization_score'),
                f"{report['personalization_score']:.1f}%"
            )
        
        # Tabs for organized display
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            t('repurposed_variants'),
            t('ethics_report'),
            t('recommendations'),
            t('visualization'),
            t('quantum_entanglement')
        ])
        
        with tab1:
            st.subheader(f"📝 {len(results['variants'])} Varian Konten")
            for i, variant in enumerate(results['variants'], 1):
                with st.expander(f"**{variant['type']}** ({variant['length']} kata)"):
                    st.code(variant['content'], language="markdown")
                    st.caption(f"Platform: {variant['platform']}")
        
        with tab2:
            st.subheader("📊 Detailed Ethics Analysis")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Score Breakdown:**")
                st.write(f"- Bias Probability: `{report['bias_probability']:.2f}%`")
                st.write(f"- Inclusivity: `{report['inclusivity_score']:.2f}%`")
                st.write(f"- Personalization: `{report['personalization_score']:.2f}%`")
                st.write(f"- Confidence Interval: `{report['confidence_interval'][0]:.1f}% - {report['confidence_interval'][1]:.1f}%`")
            
            with col2:
                st.markdown("**Benchmark Comparison:**")
                st.write(f"- AI Average 2026: `{report['benchmark_comparison']['average_ai_content_2026']:.1f}%`")
                st.write(f"- Your Score: `{report['fair_score']:.1f}%`")
                st.write(f"- Difference: `+{report['benchmark_comparison']['difference']:.1f}%`")
                
                if report['quantum_fairness_flag']:
                    st.success("✨ Quantum Fairness Flag: ACTIVE")
        
        with tab3:
            st.subheader("💡 Actionable Steps to Improve")
            for i, rec in enumerate(results['recommendations'], 1):
                st.info(f"**{i}.** {rec}")
        
        with tab4:
            st.subheader("📊 Visual Analytics")
            
            # Create and display charts
            fig = create_visualization(report)
            st.pyplot(fig)
        
        with tab5:
            st.subheader("🔬 Quantum-Inspired Value Network")
            st.caption("Visualisasi entanglement antar nilai-nilai konten (>0.5 = strong correlation)")
            
            # Create and display quantum graph
            entanglement_matrix, values, strong_links = results['entanglement']
            fig_quantum = create_quantum_graph(entanglement_matrix, values, strong_links)
            st.pyplot(fig_quantum)
            
            # Display strong links
            if strong_links:
                st.markdown("**Strong Entanglements (>0.5):**")
                for v1, v2, weight in strong_links:
                    st.write(f"- `{v1}` ↔ `{v2}`: **{weight:.2f}**")
        
        # Download Section
        st.markdown("---")
        st.header(t('download_section'))
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            # Generate PDF
            pdf_bytes = generate_pdf_report(
                results['user_name'],
                results['date'],
                report,
                results['variants'],
                results['recommendations']
            )
            
            st.download_button(
                label="📄 Download PDF Report",
                data=pdf_bytes,
                file_name=f"humane_ai_report_{results['date']}.pdf",
                mime="application/pdf",
                use_container_width=True
            )
        
        with col2:
            # Generate CSV
            df_variants = pd.DataFrame(results['variants'])
            csv = df_variants.to_csv(index=False).encode('utf-8')
            
            st.download_button(
                label="📊 Download CSV Data",
                data=csv,
                file_name=f"variants_{results['date']}.csv",
                mime="text/csv",
                use_container_width=True
            )
        
        with col3:
            # Generate JSON
            json_data = json.dumps(results, indent=2, default=str)
            
            st.download_button(
                label="📦 Download JSON Bundle",
                data=json_data,
                file_name=f"full_report_{results['date']}.json",
                mime="application/json",
                use_container_width=True
            )
    
    elif process_button and not content:
        st.error("⚠️ Mohon masukkan konten terlebih dahulu!")
    
    # Footer
    st.markdown("---")
    st.markdown(f"""
    <div class="footer">
        {t('footer')}
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
