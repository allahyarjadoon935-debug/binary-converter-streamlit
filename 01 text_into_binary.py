import streamlit as st

st.set_page_config(page_title="Binary Converter", page_icon="⚡", layout="centered")

# 🌈 Custom CSS Styling
st.markdown("""
<style>
/* Body */
body {
    background: linear-gradient(135deg, #0F0C29, #302B63, #24243E);
    font-family: 'Poppins', sans-serif;
}

/* Main container */
.main {
    background: rgba(255, 255, 255, 0.05); /* glass effect */
    backdrop-filter: blur(10px);
    padding: 40px;
    border-radius: 20px;
    box-shadow: 0 8px 30px rgba(0,0,0,0.7);
    max-width: 800px;
    margin: auto;
    margin-top: 50px;
}

/* Title */
h1 {
    text-align: center;
    color: #FFFFFF;
    font-size: 3em;
    letter-spacing: 2px;
    text-shadow: 0 0 15px #6C63FF, 0 0 30px #FF6584;
}

/* Subtitle */
h2, p {
    text-align: center;
    color: #DAD6F1;
    font-weight: 400;
    margin-bottom: 30px;
}

/* Buttons */
.stButton>button {
    background: linear-gradient(135deg, #6C63FF, #FF6584);
    color: white;
    font-weight: 700;
    font-size: 18px;
    border-radius: 15px;
    height: 50px;
    width: 100%;
    border: none;
    cursor: pointer;
    transition: all 0.4s ease;
    box-shadow: 0 5px 15px rgba(0,0,0,0.5);
}
.stButton>button:hover {
    transform: translateY(-3px) scale(1.05);
    box-shadow: 0 10px 25px rgba(108, 99, 255,0.7);
}

/* Inputs */
.stTextInput>div>div>input, .stNumberInput input {
    border-radius: 15px;
    border: 2px solid rgba(108, 99, 255,0.6);
    padding: 12px 15px;
    background: rgba(255,255,255,0.1);
    color: #FFFFFF;
    font-size: 16px;
    font-weight: 500;
    transition: all 0.3s ease;
}
.stTextInput>div>div>input:focus, .stNumberInput input:focus {
    border-color: #FF6584;
    box-shadow: 0 0 15px rgba(255,101,132,0.5);
    outline: none;
}

/* Result Box */
.result-box {
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(5px);
    color: #00FFAA;
    padding: 25px;
    border-radius: 20px;
    text-align: center;
    font-size: 20px;
    font-weight: bold;
    box-shadow: 0 5px 20px rgba(0,255,170,0.4);
    margin-top: 20px;
    word-break: break-all;
}

/* Radio buttons */
.stRadio > div > label {
    color: #FFFFFF;
    font-weight: 600;
    transition: all 0.3s ease;
}
.stRadio > div > label:hover {
    color: #FF6584;
}

/* Footer / info */
.footer {
    text-align: center;
    margin-top: 50px;
    color: #C0C0F0;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)

#REAL LOGIN AND STREAMLIT:

st.title("⚡ Binary Converter")

st.write('💻 Binary Converter ')
st.write('Convert anything into binary, fast, clean, and fun!')            

def text_to_binary(text):
    return ' '.join(format(ord(char), '08b') for char in text)

st.markdown("---")

text = st.text_input("Enter text")

if st.button("Convert Text"):
    result = text_to_binary(text)
    st.markdown(f'<div class="result-box">{result}</div>', unsafe_allow_html=True)

        
        