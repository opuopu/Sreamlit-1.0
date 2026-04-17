import streamlit as st
from gemini import generate_summary
st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)
st.set_page_config(page_title="Gemini App", page_icon="🤖")
from sidebar import render_sidebar
from rightside import render_rightside


# ── Session state ────────────────────────────────────────────
for key in ["generated", "summary_result", "quiz_result", "audio_result", "custom_result"]:
    if key not in st.session_state:
        st.session_state[key] = False if key == "generated" else None
with st.sidebar:
    uploaded_file, file_type, prompt, do_summary, do_quiz, do_audio, do_custom, generate_clicked = render_sidebar()


# ── Generate logic ───────────────────────────────────────────
if generate_clicked:
    if not uploaded_file and not prompt.strip():
        st.warning("⚠️ Upload a file or enter a prompt!")
    else:
        st.session_state.generated = True
 
        # ── Summary ✅ ──
        if do_summary and uploaded_file:
            with st.spinner("📝 Generating summary..."):
                st.session_state.summary_result = generate_summary(uploaded_file, file_type)
                uploaded_file.seek(0)           # file pointer reset
        else:
            st.session_state.summary_result = None
 
        # 🔧 Quiz     — পরে আসবে
        st.session_state.quiz_result   = "🧠 Quiz coming soon..."   if do_quiz   else None
 
        # 🔧 Audio    — পরে আসবে
        st.session_state.audio_result  = "🎧 Audio coming soon..."  if do_audio  else None
 
        # 🔧 Custom   — পরে আসবে
        st.session_state.custom_result = "✨ Custom coming soon..."  if do_custom else None
 

render_rightside(
    generated      = st.session_state.generated,
    summary_result = st.session_state.summary_result,
    quiz_result    = st.session_state.quiz_result,
    audio_result   = st.session_state.audio_result,
    custom_result  = st.session_state.custom_result,
)
 


