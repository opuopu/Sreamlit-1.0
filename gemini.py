from google import genai
from google.genai import types
import streamlit as st
import PIL.Image
import base64

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
MODEL  = "gemini-1.5-pro"  # or "gemini-2.0-pro"


# ── Helper ───────────────────────────────────────────────────
def _send(prompt, file=None, file_type=None):
    try:
        if file is None:
            response = client.models.generate_content(
                model=MODEL,
                contents=prompt
            )

        elif file_type == "image":
            img = PIL.Image.open(file)
            response = client.models.generate_content(
                model=MODEL,
                contents=[prompt, img]
            )

        elif file_type == "pdf":
            pdf_bytes = file.read()
            b64 = base64.standard_b64encode(pdf_bytes).decode("utf-8")
            response = client.models.generate_content(
                model=MODEL,
                contents=[
                    types.Part.from_bytes(
                        data=base64.b64decode(b64),
                        mime_type="application/pdf"
                    ),
                    prompt
                ]
            )

        return response.text

    except Exception as e:
        return f"❌ Error: {str(e)}"


# ════════════════════════════════════════════════════════════
#   1. SUMMARY
# ════════════════════════════════════════════════════════════
def generate_summary(file, file_type: str) -> str:
    prompt = """
    Please analyze this content and provide a well-structured summary.

    Format your response exactly like this:

    **Overview**
    Write 2-3 sentences giving a high-level overview.

    **Key Points**
    - Point 1
    - Point 2
    - Point 3
    - Point 4
    - Point 5

    **Main Takeaways**
    Write 2-3 sentences on the most important takeaways.
    """
    return _send(prompt, file, file_type)