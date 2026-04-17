import streamlit as st


def render_rightside(generated, summary_result, quiz_result, audio_result, custom_result):

    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    /* ── Page bg ── */
    .stApp {
        background: #F7F6FB;
    }
    .block-container {
        padding-top: 2rem !important;
        padding-left: 2.5rem !important;
        padding-right: 2.5rem !important;
    }

    /* ── Top bar ── */
    .top-bar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 6px;
    }
    .top-title {
        font-size: 22px;
        font-weight: 600;
        color: #0F0E17;
    }
    .top-badge {
        font-size: 11px;
        font-weight: 600;
        letter-spacing: 0.07em;
        text-transform: uppercase;
        background: #EEEDFE;
        color: #534AB7;
        padding: 4px 12px;
        border-radius: 20px;
    }

    /* ── Empty state ── */
    .empty-wrap {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        min-height: 460px;
        text-align: center;
        gap: 16px;
    }
    .empty-icon-box {
        width: 72px; height: 72px;
        background: #EEEDFE;
        border-radius: 20px;
        display: flex; align-items: center; justify-content: center;
        font-size: 30px;
        margin-bottom: 4px;
    }
    .empty-title {
        font-size: 20px;
        font-weight: 600;
        color: #2D2B4E;
    }
    .empty-sub {
        font-size: 14px;
        color: #888;
        line-height: 1.75;
        max-width: 340px;
    }
    .empty-chips {
        display: flex;
        gap: 8px;
        flex-wrap: wrap;
        justify-content: center;
        margin-top: 4px;
    }
    .echip {
        font-size: 12px;
        padding: 5px 14px;
        border-radius: 20px;
        border: 1px solid #E0DFF5;
        color: #534AB7;
        background: #fff;
        font-weight: 500;
    }

    /* ── Result cards ── */
    .rcard {
        background: #ffffff;
        border: 0.5px solid #E4E3F0;
        border-radius: 16px;
        padding: 22px 26px 24px;
        margin-bottom: 18px;
        box-shadow: 0 1px 3px rgba(83,74,183,0.05);
    }
    .rcard-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 16px;
        padding-bottom: 12px;
        border-bottom: 0.5px solid #F0EFF8;
    }
    .rcard-label {
        font-size: 12px;
        font-weight: 600;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: #534AB7;
        display: flex;
        align-items: center;
        gap: 7px;
    }
    .rcard-tag {
        font-size: 10px;
        font-weight: 600;
        padding: 3px 10px;
        border-radius: 20px;
        background: #EEEDFE;
        color: #534AB7;
        letter-spacing: 0.04em;
    }
    .rcard-body {
        font-size: 14px;
        color: #3A3850;
        line-height: 1.75;
    }

    /* ── Quiz card special ── */
    .quiz-q {
        background: #F7F6FB;
        border-radius: 10px;
        padding: 14px 16px;
        margin-bottom: 12px;
        border-left: 3px solid #534AB7;
    }
    .quiz-q-text {
        font-size: 13px;
        font-weight: 600;
        color: #0F0E17;
        margin-bottom: 8px;
    }
    .quiz-opt {
        font-size: 13px;
        color: #555;
        padding: 3px 0;
    }

    /* ── Audio card special ── */
    .audio-script {
        background: #F7F6FB;
        border-radius: 10px;
        padding: 16px 18px;
        font-size: 13px;
        color: #3A3850;
        line-height: 1.8;
        border-left: 3px solid #1D9E75;
    }

    /* ── Divider ── */
    hr {
        border: none;
        border-top: 0.5px solid #E4E3F0 !important;
        margin: 6px 0 20px !important;
    }
    </style>
    """, unsafe_allow_html=True)

    # ── Top bar ──────────────────────────────────────
    st.markdown("""
    <div class="top-bar">
        <div class="top-title">📚 Study Results</div>
        <div class="top-badge">AI Generated</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<hr>", unsafe_allow_html=True)

    # ── Empty state ──────────────────────────────────
    if not generated:
        st.markdown("""
        <div class="empty-wrap">
            <div class="empty-icon-box">✦</div>
            <div class="empty-title">Ready to generate</div>
            <div class="empty-sub">
                Upload your study material from the sidebar,<br>
                choose what you want to generate,<br>
                and click <strong>Generate with Gemini</strong>.
            </div>
            <div class="empty-chips">
                <span class="echip">📝 Summary</span>
                <span class="echip">🧠 Quiz</span>
                <span class="echip">🎧 Audio</span>
                <span class="echip">✨ Custom</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        return

    # ── Summary Card ─────────────────────────────────
    if summary_result:
        st.markdown("""
        <div class="rcard">
            <div class="rcard-header">
                <div class="rcard-label">📝 &nbsp;Summary</div>
                <div class="rcard-tag">AUTO GENERATED</div>
            </div>
            <div class="rcard-body">
        """ + summary_result + """
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ── Quiz Card ────────────────────────────────────
    if quiz_result:
        st.markdown("""
        <div class="rcard">
            <div class="rcard-header">
                <div class="rcard-label">🧠 &nbsp;Quiz</div>
                <div class="rcard-tag">5 QUESTIONS</div>
            </div>
            <div class="rcard-body">
        """ + quiz_result + """
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ── Audio Card ───────────────────────────────────
    if audio_result:
        st.markdown("""
        <div class="rcard">
            <div class="rcard-header">
                <div class="rcard-label">🎧 &nbsp;Audio Script</div>
                <div class="rcard-tag">SCRIPT READY</div>
            </div>
            <div class="audio-script">
        """ + audio_result + """
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ── Custom Card ──────────────────────────────────
    if custom_result:
        st.markdown("""
        <div class="rcard">
            <div class="rcard-header">
                <div class="rcard-label">✨ &nbsp;Custom Result</div>
                <div class="rcard-tag">CUSTOM</div>
            </div>
            <div class="rcard-body">
        """ + custom_result + """
            </div>
        </div>
        """, unsafe_allow_html=True)