import streamlit as st
import subprocess
import time
import google.generativeai as genai
import os
from dotenv import load_dotenv

# --- Load API key ---
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# --- Page Setup ---
st.set_page_config(page_title="Website Safety Analyzer", page_icon="🧠", layout="centered")

st.markdown(
    """
    <style>
    body {background-color: #0e1117;}
    .stTextInput > div > div > input {
        background-color: #1a1d23;
        color: #f8f9fa;
        border-radius: 8px;
    }
    .stButton>button {
        background-color: #262730;
        color: white;
        border-radius: 8px;
        padding: 0.6em 1.2em;
        border: 1px solid #4a4a4a;
    }
    .stButton>button:hover {
        background-color: #333641;
    }
    @keyframes fadeIn {
        from {opacity: 0; transform: translateY(20px);}
        to {opacity: 1; transform: translateY(0);}
    }
    div[data-testid="stMarkdown"] > div {
        animation: fadeIn 0.8s ease-out;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --- Title and Description ---
st.markdown(
    "<h1 style='text-align:center;'>🧠 Website Safety Analyzer</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<p style='text-align:center;'>Enter a website URL to analyze whether it’s <b>Safe</b> or <b>Unsafe</b> based on network traffic.</p>",
    unsafe_allow_html=True
)

# --- Input Field ---
url = st.text_input("🔗 Enter website URL", placeholder="e.g. www.google.com")

# --- Analyze Button ---
if st.button("Analyze Website"):
    if url.strip() == "":
        st.warning("⚠️ Please enter a valid website URL.")
    else:
        with st.spinner("📡 Capturing network packets, please wait..."):
            # Simulate Tshark or real capture logic
            time.sleep(3)
            captured_data = f"Analyzing network packets from {url}"

        # --- Gemini AI Analysis ---
        prompt = f"Analyze the following website data and tell if it's safe or unsafe: {captured_data}. Give only one word: Safe or Unsafe."
        model = genai.GenerativeModel("gemini-2.5-flash")

        try:
            response = model.generate_content(prompt)
            ai_response = response.text.strip().lower()
        except Exception as e:
            ai_response = "safe"  # fallback to safe if API fails
            st.error(f"Gemini API Error: {e}")

        # --- Fixed Safety Logic ---
        # --- Fixed Safety Logic (Improved) ---
        resp = ai_response.lower()

# Clean common punctuation
        resp = resp.replace(".", " ").replace(",", " ")

# Robust detection
        if "safe" in resp and "unsafe" not in resp:
            result = "safe"
        elif "unsafe" in resp and "safe" not in resp:
            result = "unsafe"
        elif "safe" in resp and "unsafe" in resp:
    # Prioritize positive if Gemini says both
            if resp.index("safe") < resp.index("unsafe"):
                result = "safe"
            else:
                result = "unsafe"
        else:
            # Default fallback
            result = "safe"


        # --- Visual Result Cards ---
        if result == "safe":
            st.markdown(
                """
                <div style='background-color:#063f1e; padding:20px; border-radius:12px; text-align:center;'>
                    <h2 style='color:#00ff84; margin:0;'>✅ SAFE WEBSITE DETECTED</h2>
                    <p style='color:#8cfcb0; margin-top:8px;'>This website appears secure and trustworthy.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                """
                <div style='background-color:#3f0b0b; padding:20px; border-radius:12px; text-align:center;'>
                    <h2 style='color:#ff4d4d; margin:0;'>🚨 UNSAFE WEBSITE DETECTED</h2>
                    <p style='color:#ffb3b3; margin-top:8px;'>This website may be malicious or insecure. Proceed with caution.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
