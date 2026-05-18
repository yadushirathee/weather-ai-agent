import base64
import streamlit as st
from agent import generate_response

st.set_page_config(page_title="AI Weather Agent", layout="wide")

def get_base64(img_file):
    with open(img_file, "rb") as file:
        return base64.b64encode(file.read()).decode()

img = get_base64("sky.jpg")

st.markdown(f"""
<style>
.stApp {{
    background-image:
        linear-gradient(rgba(255,255,255,0.20), rgba(255,255,255,0.20)),
        url("data:image/jpg;base64,{img}");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}}

.block-container {{
    max-width: 980px;
    padding-top: 140px;
}}

.title {{
    text-align: center;
    font-size: 54px;
    font-weight: 900;
    color: white;
    text-shadow: 3px 3px 14px rgba(0,0,0,0.65);
    margin-bottom: 8px;
}}

.subtitle {{
    text-align: center;
    font-size: 18px;
    color: #1f2937;
    margin-bottom: 38px;
    font-weight: 500;
}}

div[data-testid="stHorizontalBlock"] {{
    align-items: center;
}}

.stTextInput > div > div > input {{
    height: 48px;
    border-radius: 14px;
    font-size: 17px;
    padding-left: 18px;
    background: rgba(255,255,255,0.85);
    border: 2px solid rgba(255,255,255,0.95);
    color: #1f2937;
}}

.stTextInput > div > div > input::placeholder {{
    color: #6b7280;
    opacity: 1;
}}

.stButton > button {{
    height: 48px;
    width: 100%;
    border-radius: 14px;
    background: linear-gradient(135deg, #ff4b4b, #ff6b6b);
    color: white;
    font-size: 16px;
    font-weight: 700;
    border: none;
    margin-top: 0px;
    box-shadow: 0px 6px 15px rgba(255,75,75,0.30);
}}

.stButton > button:hover {{
    background: linear-gradient(135deg, #ff3b3b, #ff5757);
    color: white;
    border: none;
}}

.feature-card {{
    background: rgba(255,255,255,0.42);
    backdrop-filter: blur(10px);
    border-radius: 18px;
    padding: 14px 12px;
    text-align: center;
    box-shadow: 0px 6px 16px rgba(0,0,0,0.12);
    min-height: 120px;
}}

.icon-circle {{
    height: 42px;
    width: 42px;
    border-radius: 50%;
    background: rgba(255,255,255,0.78);
    display: flex;
    align-items: center;
    justify-content: center;
    margin: auto;
    font-size: 22px;
}}

.feature-title {{
    font-size: 15px;
    font-weight: 800;
    margin-top: 9px;
    color: #1f2937;
}}

.feature-text {{
    font-size: 12px;
    color: #1f2937;
    margin-top: 5px;
    line-height: 1.3;
}}

.result-card {{
    background: rgba(255,255,255,0.90);
    border-radius: 18px;
    padding: 20px;
    color: #111827;
    font-size: 16px;
    box-shadow: 0px 8px 22px rgba(0,0,0,0.18);
    margin-top: 24px;
}}

.footer {{
    text-align: center;
    margin-top: 34px;
    font-size: 14px;
    color: #1f2937;
}}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">🌦 AI Weather Agent</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="subtitle">Ask anything about the weather, anywhere in the world.</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns([4.3, 1.4], vertical_alignment="center")

with col1:
    query = st.text_input(
        label="City",
        placeholder="🔍  Type the city name",
        label_visibility="collapsed"
    )

with col2:
    button = st.button("☁️ Get Weather", use_container_width=True)

if button:
    if query.strip():
        response = generate_response(query.strip())
        st.markdown(f"""
        <div class="result-card">
            {response.replace(chr(10), "<br>")}
        </div>
        """, unsafe_allow_html=True)
    else:
        st.warning("Please enter a city name.")

st.markdown("<br>", unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown("""
    <div class="feature-card">
        <div class="icon-circle">💧</div>
        <div class="feature-title">Real-time Data</div>
        <div class="feature-text">Latest weather updates.</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="feature-card">
        <div class="icon-circle">🌐</div>
        <div class="feature-title">Global Coverage</div>
        <div class="feature-text">Any city worldwide.</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="feature-card">
        <div class="icon-circle">📈</div>
        <div class="feature-title">Smart Insights</div>
        <div class="feature-text">Useful recommendations.</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown("""
    <div class="feature-card">
        <div class="icon-circle">🛡️</div>
        <div class="feature-title">Reliable & Fast</div>
        <div class="feature-text">Quick weather results.</div>
    </div>
    """, unsafe_allow_html=True)
