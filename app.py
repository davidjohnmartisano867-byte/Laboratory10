# ============================================================
# Lab 10.0 - Multi-Modal AI App (Enhanced UI)
# ============================================================

import streamlit as st
import requests
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="AI Studio Pro",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# ENHANCED CSS STYLING
# --------------------------------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }

    /* ===== HEADER SECTION ===== */
    .hero-section {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        padding: 40px 20px;
        border-radius: 20px;
        margin-bottom: 30px;
        position: relative;
        overflow: hidden;
        border: 1px solid rgba(255,255,255,0.1);
        box-shadow: 0 20px 60px rgba(0,0,0,0.3);
    }

    .hero-section::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(120,119,198,0.3) 0%, transparent 50%);
        animation: rotate 20s linear infinite;
    }

    @keyframes rotate {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }

    .hero-title {
        font-size: 3rem !important;
        font-weight: 800 !important;
        background: linear-gradient(to right, #fff, #a78bfa, #818cf8, #a78bfa, #fff);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shimmer 3s linear infinite;
        text-align: center;
        position: relative;
        z-index: 1;
        margin-bottom: 10px;
        letter-spacing: -1px;
    }

    @keyframes shimmer {
        to { background-position: 200% center; }
    }

    .hero-subtitle {
        color: #a5b4fc !important;
        text-align: center;
        font-size: 1.1rem;
        position: relative;
        z-index: 1;
        font-weight: 300;
        letter-spacing: 0.5px;
    }

    .hero-badges {
        display: flex;
        justify-content: center;
        gap: 15px;
        margin-top: 20px;
        position: relative;
        z-index: 1;
    }

    .badge {
        background: rgba(255,255,255,0.1);
        backdrop-filter: blur(10px);
        padding: 8px 20px;
        border-radius: 50px;
        font-size: 0.85rem;
        color: #e0e7ff;
        border: 1px solid rgba(255,255,255,0.15);
        display: flex;
        align-items: center;
        gap: 8px;
        transition: all 0.3s ease;
    }

    .badge:hover {
        background: rgba(255,255,255,0.2);
        transform: translateY(-2px);
    }

    /* ===== SIDEBAR ===== */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f172a 0%, #1e1b4b 50%, #0f172a 100%) !important;
        border-right: 1px solid rgba(139,92,246,0.3) !important;
    }

    [data-testid="stSidebar"]::before {
        content: '';
        position: fixed;
        top: 0;
        right: 0;
        width: 300px;
        height: 100%;
        background: radial-gradient(circle at 50% 0%, rgba(139,92,246,0.15) 0%, transparent 50%);
        pointer-events: none;
    }

    .sidebar-title {
        color: #f8fafc !important;
        font-size: 1.5rem !important;
        font-weight: 700 !important;
        display: flex;
        align-items: center;
        gap: 10px;
        margin-bottom: 10px;
    }

    .sidebar-section {
        background: rgba(30,27,75,0.5);
        border-radius: 15px;
        padding: 20px;
        margin-bottom: 20px;
        border: 1px solid rgba(139,92,246,0.2);
        backdrop-filter: blur(10px);
    }

    .sidebar-label {
        color: #a5b4fc !important;
        font-size: 0.8rem !important;
        font-weight: 600 !important;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin-bottom: 10px;
    }

    /* ===== TABS ===== */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(15,23,42,0.5);
        padding: 8px;
        border-radius: 16px;
        border: 1px solid rgba(139,92,246,0.2);
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 12px !important;
        padding: 14px 30px !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        background: transparent !important;
        color: #94a3b8 !important;
        transition: all 0.3s ease !important;
        border: 1px solid transparent !important;
    }

    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(139,92,246,0.1) !important;
        color: #c4b5fd !important;
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #7c3aed, #6366f1) !important;
        color: #ffffff !important;
        border: 1px solid rgba(139,92,246,0.5) !important;
        box-shadow: 0 4px 15px rgba(124,58,237,0.4) !important;
    }

    /* ===== CHAT MESSAGES ===== */
    .stChatMessage {
        border-radius: 20px !important;
        padding: 20px !important;
        margin: 10px 0 !important;
        border: 1px solid rgba(0,0,0,0.05) !important;
    }

    [data-testid="stChatMessage"][data-testid*="assistant"] {
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%) !important;
        border-left: 4px solid #7c3aed !important;
    }

    [data-testid="stChatMessage"][data-testid*="user"] {
        background: linear-gradient(135deg, #7c3aed 0%, #6366f1 100%) !important;
        color: white !important;
    }

    [data-testid="stChatMessage"][data-testid*="user"] p {
        color: white !important;
    }

    /* ===== INPUT FIELDS ===== */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        border-radius: 12px !important;
        border: 2px solid #e2e8f0 !important;
        padding: 15px 20px !important;
        font-size: 1rem !important;
        transition: all 0.3s ease !important;
        background: #f8fafc !important;
    }

    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #7c3aed !important;
        box-shadow: 0 0 0 4px rgba(124,58,237,0.1) !important;
        background: white !important;
    }

    .stChatInputContainer {
        border-radius: 20px !important;
        border: 2px solid #e2e8f0 !important;
        overflow: hidden !important;
        transition: all 0.3s ease !important;
    }

    .stChatInputContainer:focus-within {
        border-color: #7c3aed !important;
        box-shadow: 0 0 0 4px rgba(124,58,237,0.1) !important;
    }

    /* ===== BUTTONS ===== */
    .stButton > button {
        border-radius: 12px !important;
        font-weight: 600 !important;
        padding: 12px 24px !important;
        transition: all 0.3s ease !important;
        border: none !important;
        text-transform: none !important;
        letter-spacing: 0.3px !important;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.15) !important;
    }

    .stButton > button:active {
        transform: translateY(0) !important;
    }

    /* Primary Button */
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #7c3aed, #6366f1) !important;
        box-shadow: 0 4px 15px rgba(124,58,237,0.4) !important;
    }

    .stButton > button[kind="primary"]:hover {
        box-shadow: 0 8px 30px rgba(124,58,237,0.5) !important;
    }

    /* ===== STYLE PRESET BUTTONS ===== */
    .style-btn {
        background: rgba(124,58,237,0.08) !important;
        border: 2px solid rgba(124,58,237,0.2) !important;
        border-radius: 15px !important;
        padding: 15px 10px !important;
        font-size: 0.85rem !important;
        font-weight: 600 !important;
        color: #6d28d9 !important;
        transition: all 0.3s ease !important;
        cursor: pointer !important;
        text-align: center !important;
    }

    .style-btn:hover {
        background: linear-gradient(135deg, #7c3aed, #6366f1) !important;
        color: white !important;
        border-color: #7c3aed !important;
        transform: translateY(-3px) !important;
        box-shadow: 0 8px 25px rgba(124,58,237,0.3) !important;
    }

    /* ===== IMAGE CONTAINER ===== */
    .image-showcase {
        background: linear-gradient(135deg, #1e1b4b 0%, #0f172a 100%);
        border-radius: 25px;
        padding: 30px;
        margin: 25px 0;
        border: 1px solid rgba(139,92,246,0.3);
        box-shadow: 0 25px 60px rgba(0,0,0,0.3);
        position: relative;
        overflow: hidden;
    }

    .image-showcase::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(139,92,246,0.1) 0%, transparent 50%);
        pointer-events: none;
    }

    .image-showcase img {
        border-radius: 20px;
        box-shadow: 0 20px 50px rgba(0,0,0,0.5);
        max-width: 100%;
        position: relative;
        z-index: 1;
        border: 2px solid rgba(255,255,255,0.1);
    }

    .image-title {
        color: #f8fafc !important;
        font-size: 1.3rem !important;
        font-weight: 700 !important;
        margin-bottom: 20px;
        display: flex;
        align-items: center;
        gap: 10px;
        position: relative;
        z-index: 1;
    }

    /* ===== INFO CARDS ===== */
    .info-card {
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
        border-radius: 16px;
        padding: 20px;
        border: 1px solid #e2e8f0;
        margin: 15px 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
    }

    .info-card-title {
        color: #475569 !important;
        font-size: 0.8rem !important;
        font-weight: 600 !important;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 10px;
    }

    /* ===== STATUS BOXES ===== */
    .status-success {
        background: linear-gradient(135deg, #dcfce7 0%, #bbf7d0 100%) !important;
        color: #166534 !important;
        padding: 15px 20px !important;
        border-radius: 12px !important;
        border: 1px solid #86efac !important;
        display: flex;
        align-items: center;
        gap: 10px;
        font-weight: 500;
    }

    .status-error {
        background: linear-gradient(135deg, #fee2e2 0%, #fecaca 100%) !important;
        color: #991b1b !important;
        padding: 15px 20px !important;
        border-radius: 12px !important;
        border: 1px solid #fca5a5 !important;
        display: flex;
        align-items: center;
        gap: 10px;
        font-weight: 500;
    }

    .status-warning {
        background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%) !important;
        color: #92400e !important;
        padding: 15px 20px !important;
        border-radius: 12px !important;
        border: 1px solid #fcd34d !important;
        display: flex;
        align-items: center;
        gap: 10px;
        font-weight: 500;
    }

    /* ===== DOWNLOAD BUTTON ===== */
    .download-btn {
        background: linear-gradient(135deg, #059669, #10b981) !important;
        color: white !important;
        padding: 15px 30px !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        border: none !important;
        cursor: pointer !important;
        transition: all 0.3s ease !important;
        display: inline-flex !important;
        align-items: center !important;
        gap: 10px !important;
        text-decoration: none !important;
        box-shadow: 0 4px 15px rgba(5,150,105,0.4) !important;
    }

    .download-btn:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 25px rgba(5,150,105,0.5) !important;
    }

    /* ===== HISTORY SECTION ===== */
    .history-card {
        background: white;
        border-radius: 16px;
        overflow: hidden;
        border: 1px solid #e2e8f0;
        margin: 15px 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
        transition: all 0.3s ease;
    }

    .history-card:hover {
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
    }

    /* ===== FOOTER ===== */
    .footer-section {
        background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #0f172a 100%);
        border-radius: 20px;
        padding: 40px 20px;
        margin-top: 50px;
        border: 1px solid rgba(139,92,246,0.2);
        text-align: center;
    }

    .footer-title {
        color: #f8fafc !important;
        font-size: 1.2rem !important;
        font-weight: 700 !important;
        margin-bottom: 10px;
    }

    .footer-text {
        color: #94a3b8 !important;
        font-size: 0.9rem;
        margin: 5px 0;
    }

    .footer-tech {
        display: flex;
        justify-content: center;
        gap: 15px;
        margin-top: 20px;
        flex-wrap: wrap;
    }

    .tech-badge {
        background: rgba(139,92,246,0.15);
        color: #a78bfa;
        padding: 8px 16px;
        border-radius: 50px;
        font-size: 0.8rem;
        font-weight: 500;
        border: 1px solid rgba(139,92,246,0.3);
    }

    /* ===== SEPARATOR ===== */
    .separator {
        height: 2px;
        background: linear-gradient(to right, transparent, #7c3aed, transparent);
        margin: 30px 0;
        border-radius: 2px;
    }

    /* ===== SLIDER ===== */
    .stSlider > div > div > div {
        background: linear-gradient(to right, #7c3aed, #6366f1) !important;
    }

    /* ===== EXPANDER ===== */
    .streamlit-expanderHeader {
        background: #f8fafc !important;
        border-radius: 12px !important;
        border: 1px solid #e2e8f0 !important;
        font-weight: 600 !important;
    }

    /* ===== SELECTION BOX ===== */
    .stSelectbox > div > div {
        border-radius: 12px !important;
        border: 2px solid #e2e8f0 !important;
    }

    /* ===== ANIMATIONS ===== */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .fade-in {
        animation: fadeIn 0.5s ease forwards;
    }

    /* ===== SCROLLBAR ===== */
    ::-webkit-scrollbar {
        width: 8px;
    }

    ::-webkit-scrollbar-track {
        background: #f1f5f9;
    }

    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #7c3aed, #6366f1);
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------
if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = [
        {"role": "assistant", "content": "👋 Hello! I'm your AI assistant powered by **Groq**. I'm super fast and ready to help you with anything!"}
    ]

if "groq_client" not in st.session_state:
    groq_api_key = os.getenv("GROQ_API_KEY", "")
    st.session_state.groq_client = Groq(api_key=groq_api_key) if groq_api_key else None

if "image_history" not in st.session_state:
    st.session_state.image_history = []

# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------
st.markdown("""
<div class="hero-section">
    <h1 class="hero-title">✨ AI Studio Pro</h1>
    <p class="hero-subtitle">Your All-in-One AI Creative Workspace</p>
    <div class="hero-badges">
        <div class="badge">⚡ Groq-Powered</div>
        <div class="badge">🎨 Image Generation</div>
        <div class="badge">🚀 Real-time</div>
    </div>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------
with st.sidebar:
    st.markdown('<div class="sidebar-title">⚙️ Control Panel</div>', unsafe_allow_html=True)
    st.markdown('<div class="separator"></div>', unsafe_allow_html=True)

    # API Configuration
    with st.container():
        st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
        st.markdown('<p class="sidebar-label">🔑 API Configuration</p>', unsafe_allow_html=True)

        api_key_input = st.text_input(
            "Groq API Key:",
            type="password",
            value=os.getenv("GROQ_API_KEY", ""),
            help="Get your key at console.groq.com",
            key="api_key_input"
        )

        if api_key_input and api_key_input.startswith("gsk_"):
            st.session_state.groq_client = Groq(api_key=api_key_input)
            st.markdown('<div class="status-success">✅ API Key Connected</div>', unsafe_allow_html=True)
        elif api_key_input and not api_key_input.startswith("gsk_"):
            st.markdown('<div class="status-error">❌ Invalid Key Format</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="status-warning">⚠️ No API Key</div>', unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

    # Model Selection
    with st.container():
        st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
        st.markdown('<p class="sidebar-label">🧠 AI Model</p>', unsafe_allow_html=True)

        selected_model = st.selectbox(
            "Select Model:",
            options=[
                "llama-3.3-70b-versatile",
                "llama-3.1-8b-instant",
                "llama3-70b-8192",
                "mixtral-8x7b-32768",
                "gemma2-9b-it"
            ],
            index=0,
            label_visibility="collapsed"
        )

        st.markdown('</div>', unsafe_allow_html=True)

    # Image Settings
    with st.container():
        st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
        st.markdown('<p class="sidebar-label">🖼️ Image Settings</p>', unsafe_allow_html=True)

        image_width = st.slider("Width", 256, 1024, 768, 64, key="width_slider")
        image_height = st.slider("Height", 256, 1024, 512, 64, key="height_slider")

        st.markdown('</div>', unsafe_allow_html=True)

    # Actions
    with st.container():
        st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
        st.markdown('<p class="sidebar-label">🎯 Actions</p>', unsafe_allow_html=True)

        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.chat_messages = [
                {"role": "assistant", "content": "🧹 Chat cleared! How can I help you?"}
            ]
            st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)

    # About
    with st.container():
        st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
        st.markdown('<p class="sidebar-label">ℹ️ About</p>', unsafe_allow_html=True)
        st.markdown("""
        <div style="color: #cbd5e1; font-size: 0.85rem; line-height: 1.6;">
            <p><strong>Lab 10.0 - NLP</strong></p>
            <p>Made with ❤️ for AI 10.0</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

# --------------------------------------------------
# MAIN TABS
# --------------------------------------------------
tab1, tab2 = st.tabs(["💬 AI Chat", "🎨 Image Studio"])

# ==================================================
# TAB 1: AI CHAT
# ==================================================
with tab1:
    st.markdown("""
    <div style="margin-bottom: 25px;">
        <h2 style="color: #1e293b; margin-bottom: 5px;">💬 Chat with AI</h2>
        <p style="color: #64748b; font-size: 0.95rem;">Ask anything and get instant, intelligent responses</p>
    </div>
    """, unsafe_allow_html=True)

    # Display messages
    for message in st.session_state.chat_messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    if prompt := st.chat_input("Type your message here..."):
        st.session_state.chat_messages.append({"role": "user", "content": prompt})

        with st.chat_message("user"):
            st.markdown(prompt)

        if not st.session_state.groq_client:
            with st.chat_message("assistant"):
                st.error("❌ Please set your Groq API Key in the sidebar!")
                st.session_state.chat_messages.append({
                    "role": "assistant",
                    "content": "Error: No API key found."
                })
        else:
            with st.chat_message("assistant"):
                response_placeholder = st.empty()
                response_placeholder.markdown("⏳ *Thinking...*")

                try:
                    chat_completion = st.session_state.groq_client.chat.completions.create(
                        messages=[
                            {"role": "system", "content": "You are a helpful, friendly AI assistant. Use markdown formatting. Be concise but thorough."},
                            *st.session_state.chat_messages
                        ],
                        model=selected_model,
                        temperature=0.7,
                        max_tokens=2048,
                        top_p=0.9
                    )

                    ai_response = chat_completion.choices[0].message.content
                    response_placeholder.markdown(ai_response)
                    st.session_state.chat_messages.append({"role": "assistant", "content": ai_response})

                except Exception as e:
                    error_msg = f"❌ Error: {str(e)}"
                    response_placeholder.error(error_msg)
                    st.session_state.chat_messages.append({"role": "assistant", "content": error_msg})

# ==================================================
# TAB 2: IMAGE GENERATOR
# ==================================================
with tab2:
    st.markdown("""
    <div style="margin-bottom: 25px;">
        <h2 style="color: #1e293b; margin-bottom: 5px;">🎨 Image Studio</h2>
        <p style="color: #64748b; font-size: 0.95rem;">Describe your vision and watch it come to life</p>
    </div>
    """, unsafe_allow_html=True)

    # Prompt Input
    st.markdown('<div class="info-card">', unsafe_allow_html=True)
    st.markdown('<p class="info-card-title">📝 Your Prompt</p>', unsafe_allow_html=True)

    img_prompt = st.text_area(
        "Describe the image:",
        placeholder="A majestic dragon flying over a crystal lake at sunset, fantasy art, highly detailed, 4K",
        height=120,
        key="image_prompt",
        label_visibility="collapsed"
    )

    st.markdown('</div>', unsafe_allow_html=True)

    # Style Presets
    st.markdown('<p style="color: #475569; font-size: 0.85rem; font-weight: 600; margin: 20px 0 15px;">🎨 Quick Styles</p>', unsafe_allow_html=True)

    col1, col2, col3, col4, col5 = st.columns(5)

    styles = {
        "📸 Real": ", photorealistic, 8K, ultra detailed",
        "🎌 Anime": ", anime style, Studio Ghibli, vibrant",
        "🖌️ Oil": ", oil painting, classical art, rich colors",
        "🌆 Cyber": ", cyberpunk, neon lights, futuristic",
        "💧 Water": ", watercolor, soft, artistic, delicate"
    }

    selected_style = None
    for col, (name, suffix) in zip([col1, col2, col3, col4, col5], styles.items()):
        if col.button(name, use_container_width=True, key=f"style_{name}"):
            selected_style = suffix

    # Advanced Settings
    with st.expander("⚙️ Advanced Settings"):
        col_a, col_b = st.columns(2)
        with col_a:
            seed = st.number_input("🎲 Seed", value=42, min_value=0, max_value=999999)
        with col_b:
            st.markdown("<p style='margin-top: 25px; color: #64748b; font-size: 0.85rem;'>Same seed = same result</p>", unsafe_allow_html=True)

    # Generate Button
    st.markdown('<div class="separator"></div>', unsafe_allow_html=True)

    generate_col1, generate_col2, generate_col3 = st.columns([2, 1, 2])
    with generate_col2:
        generate_btn = st.button("🚀 Generate", type="primary", use_container_width=True)

    # Image Generation
    if generate_btn:
        if not img_prompt.strip():
            st.markdown('<div class="status-warning">⚠️ Please enter a description</div>', unsafe_allow_html=True)
        else:
            full_prompt = img_prompt + (selected_style if selected_style else "")

            with st.spinner("🎨 Creating your masterpiece..."):
                try:
                    encoded_prompt = requests.utils.quote(full_prompt)
                    image_url = (
                        f"https://image.pollinations.ai/prompt/{encoded_prompt}"
                        f"?width={image_width}&height={image_height}"
                        f"&seed={seed}&nologo=true"
                    )

                    response = requests.get(image_url, timeout=60)
                    response.raise_for_status()

                    # Display Image
                    st.markdown(f"""
                    <div class="image-showcase">
                        <div class="image-title">✨ Generated Image</div>
                        <img src="{image_url}" alt="Generated Image">
                    </div>
                    """, unsafe_allow_html=True)

                    # Details
                    col_d1, col_d2 = st.columns(2)

                    with col_d1:
                        st.markdown('<div class="info-card">', unsafe_allow_html=True)
                        st.markdown('<p class="info-card-title">📋 Prompt Used</p>', unsafe_allow_html=True)
                        st.info(full_prompt)
                        st.markdown('</div>', unsafe_allow_html=True)

                    with col_d2:
                        st.markdown('<div class="info-card">', unsafe_allow_html=True)
                        st.markdown('<p class="info-card-title">⚙️ Settings</p>', unsafe_allow_html=True)
                        st.json({
                            "Model": "Pollinations.ai",
                            "Size": f"{image_width}×{image_height}",
                            "Seed": seed,
                            "Style": selected_style.replace(", ", "") if selected_style else "None"
                        })
                        st.markdown('</div>', unsafe_allow_html=True)

                    # Download Buttons
                    st.markdown('<div class="separator"></div>', unsafe_allow_html=True)
                    st.markdown('<p style="color: #475569; font-weight: 600; margin-bottom: 15px;">💾 Save Your Image</p>', unsafe_allow_html=True)

                    dl_col1, dl_col2, dl_col3 = st.columns([1, 1, 1])

                    with dl_col1:
                        st.markdown(f'<a href="{image_url}" download="ai_image.png" target="_blank"><div class="download-btn">⬇️ Download</div></a>', unsafe_allow_html=True)

                    with dl_col2:
                        if st.button("🔄 Regenerate", use_container_width=True):
                            st.session_state.seed_val = seed + 1
                            st.rerun()

                    with dl_col3:
                        if st.button("📋 Copy URL", use_container_width=True):
                            st.code(image_url)

                    # Save to history
                    st.session_state.image_history.append({
                        "prompt": full_prompt,
                        "url": image_url,
                        "size": f"{image_width}×{image_height}"
                    })

                except requests.exceptions.Timeout:
                    st.markdown('<div class="status-error">⏱️ Request timed out. Try again.</div>', unsafe_allow_html=True)
                except Exception as e:
                    st.markdown(f'<div class="status-error">❌ Error: {str(e)}</div>', unsafe_allow_html=True)

    # History
    if st.session_state.image_history:
        st.markdown('<div class="separator"></div>', unsafe_allow_html=True)
        st.markdown("""
        <div style="margin-bottom: 20px;">
            <h3 style="color: #1e293b;">📜 Generation History</h3>
        </div>
        """, unsafe_allow_html=True)

        for idx, item in enumerate(reversed(st.session_state.image_history[-5:])):
            with st.expander(f"🖼️ Image #{len(st.session_state.image_history) - idx}"):
                st.image(item["url"], width=500)
                st.caption(f"**Prompt:** {item['prompt'][:150]}...")
                st.caption(f"**Size:** {item['size']}")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.markdown("""
<div class="footer-section">
    <div class="footer-title">🤖 Lab 10.0 - Multi-Modal AI App</div>
    <p class="footer-text">Natural Language Processing (Large Language Models)</p>
    <p class="footer-text">Artificial Intelligence 10.0 | May 25, 2026</p>
    <div class="footer-tech">
        <span class="tech-badge">⚡ Groq</span>
        <span class="tech-badge">🎨 Pollinations.ai</span>
        <span class="tech-badge">🔥 Streamlit</span>
    </div>
</div>
""", unsafe_allow_html=True)