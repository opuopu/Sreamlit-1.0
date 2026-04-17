import streamlit as st


def render_sidebar():

    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&display=swap');

    [data-testid="stSidebar"] {
        background: #0F0E17 !important;
    }
    [data-testid="stSidebar"] > div:first-child {
        padding: 0 !important;
    }
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] div {
        color: #C8C7DC !important;
        font-family: 'DM Sans', sans-serif !important;
    }
    [data-testid="stSidebar"] [data-testid="stFileUploader"] {
        background: #1A1928 !important;
        border: 1.5px dashed #3D3A6B !important;
        border-radius: 12px !important;
        padding: 6px !important;
    }
    [data-testid="stSidebar"] [data-testid="stFileUploader"]:hover {
        border-color: #7F77DD !important;
    }
    [data-testid="stSidebar"] textarea {
        background: #1A1928 !important;
        border: 1px solid #2D2B4E !important;
        border-radius: 10px !important;
        color: #E8E8F0 !important;
        font-size: 13px !important;
        font-family: 'DM Sans', sans-serif !important;
    }
    [data-testid="stSidebar"] textarea:focus {
        border-color: #7F77DD !important;
        box-shadow: none !important;
    }
    [data-testid="stSidebar"] textarea::placeholder {
        color: #3D3A6B !important;
    }
    [data-testid="stSidebar"] [data-testid="stCheckbox"] {
        background: #1A1928 !important;
        border: 1px solid #2D2B4E !important;
        border-radius: 10px !important;
        padding: 9px 14px !important;
        margin: 4px 0 !important;
    }
    [data-testid="stSidebar"] [data-testid="stCheckbox"]:hover {
        border-color: #534AB7 !important;
    }
    [data-testid="stSidebar"] .stButton > button {
        background: #534AB7 !important;
        color: #fff !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        font-size: 14px !important;
        padding: 13px !important;
        width: 100% !important;
        letter-spacing: 0.02em !important;
        transition: background 0.2s !important;
        font-family: 'DM Sans', sans-serif !important;
    }
    [data-testid="stSidebar"] .stButton > button:hover {
        background: #6B62CC !important;
    }
    [data-testid="stSidebar"] .stButton > button:active {
        background: #3C3489 !important;
        transform: scale(0.98) !important;
    }
    </style>
    """, unsafe_allow_html=True)

    # ── Header ──────────────────────────────────────
    st.markdown("""
    <div style="padding:24px 20px 18px; border-bottom:1px solid #1E1D35; margin-bottom:4px;">
        <div style="display:flex; align-items:center; gap:10px; margin-bottom:5px;">
            <div style="width:32px; height:32px; background:#534AB7; border-radius:9px;
                        display:flex; align-items:center; justify-content:center;
                        font-size:16px; flex-shrink:0;">✦</div>
            <span style="font-size:16px; font-weight:600; color:#E8E8F0 !important;">
                AI Study Assistant
            </span>
        </div>
        <div style="font-size:12px; color:#4A4870 !important; padding-left:42px;">
            Upload · Prompt · Generate
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)

    # ── Upload ──────────────────────────────────────
    st.markdown("""
    <div style="font-size:11px; font-weight:600; color:#4A4870 !important;
                letter-spacing:0.09em; text-transform:uppercase;
                padding:0 4px; margin-bottom:8px;">
        📎 &nbsp;Upload File
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "upload",
        type=["pdf", "jpg", "jpeg", "png"],
        label_visibility="collapsed"
    )

    if uploaded_file:
        file_type  = "pdf" if uploaded_file.type == "application/pdf" else "image"
        icon       = "📄" if file_type == "pdf" else "🖼️"
        size_kb    = round(uploaded_file.size / 1024, 1)
        name       = uploaded_file.name
        short_name = name[:26] + "..." if len(name) > 26 else name

        st.markdown(f"""
        <div style="background:#1A1928; border:1px solid #2D2B4E; border-radius:10px;
                    padding:10px 14px; display:flex; align-items:center;
                    gap:10px; margin-top:8px;">
            <span style="font-size:22px; flex-shrink:0;">{icon}</span>
            <div>
                <div style="font-size:12px; font-weight:500; color:#E8E8F0 !important;">
                    {short_name}
                </div>
                <div style="font-size:11px; color:#4A4870 !important;">
                    {size_kb} KB &nbsp;·&nbsp; {file_type.upper()}
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        file_type = None

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

    # ── Prompt ──────────────────────────────────────
    st.markdown("""
    <div style="font-size:11px; font-weight:600; color:#4A4870 !important;
                letter-spacing:0.09em; text-transform:uppercase;
                padding:0 4px; margin-bottom:8px;">
        💬 &nbsp;Your Prompt
    </div>
    """, unsafe_allow_html=True)

    prompt = st.text_area(
        "prompt",
        placeholder="e.g. Summarize chapter 3 and make a quiz from it...",
        height=110,
        label_visibility="collapsed"
    )

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

    # ── Generate Options ─────────────────────────────
    st.markdown("""
    <div style="font-size:11px; font-weight:600; color:#4A4870 !important;
                letter-spacing:0.09em; text-transform:uppercase;
                padding:0 4px; margin-bottom:10px;">
        ⚡ &nbsp;What to Generate
    </div>
    """, unsafe_allow_html=True)

    do_summary = st.checkbox("📝  Summary",      value=True)
    do_quiz    = st.checkbox("🧠  Quiz",          value=True)
    do_audio   = st.checkbox("🎧  Audio Script",  value=False)
    do_custom  = st.checkbox("✨  Custom Prompt", value=False)

    st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)

    # ── Generate Button ──────────────────────────────
    generate_clicked = st.button("✦  Generate with Gemini", use_container_width=True)

    # ── Footer ──────────────────────────────────────
    st.markdown("""
    <div style="position:fixed; bottom:0; left:0; width:244px;
                padding:12px 20px; background:#0F0E17;
                border-top:1px solid #1E1D35;">
        <div style="font-size:11px; color:#2D2B4E !important; text-align:center;">
            Powered by Google Gemini 1.5 Flash
        </div>
    </div>
    """, unsafe_allow_html=True)

    return uploaded_file, file_type, prompt, do_summary, do_quiz, do_audio, do_custom, generate_clicked