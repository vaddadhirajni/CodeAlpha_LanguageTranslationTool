
import streamlit as st
import requests
import html

st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="centered"
)

languages = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar"
}

if "result" not in st.session_state:
    st.session_state.result = ""

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #eef2ff, #fdf2ff);
}

.main-title {
    text-align: center;
    color: #4936a8;
    font-size: 38px;
    font-weight: 800;
}

.subtitle {
    text-align: center;
    color: #666680;
    font-size: 16px;
    margin-bottom: 25px;
}

.section-title {
    color: #4936a8;
    font-size: 21px;
    font-weight: 700;
}

.stTextArea textarea {
    border: 2px solid #c9c4ed;
    border-radius: 12px;
    background-color: white;
}

.stButton button {
    background: linear-gradient(90deg, #5946c8, #8466e8);
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: bold;
    min-height: 45px;
    width: 100%;
}

.footer {
    text-align: center;
    color: #777;
    font-size: 13px;
    padding: 15px;
}
</style>
""", unsafe_allow_html=True)


# Translation function
def translate_text(text, source, target):
    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": text,
        "langpair": f"{source}|{target}"
    }

    response = requests.get(
        url,
        params=params,
        timeout=20
    )

    response.raise_for_status()
    data = response.json()

    if data.get("responseStatus") != 200:
        raise Exception("Translation service error")

    return html.unescape(
        data["responseData"]["translatedText"]
    )


# Header
st.markdown(
    '<div class="main-title">🌍 AI Language Translator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Break language barriers with smart translation ✨</div>',
    unsafe_allow_html=True
)

st.divider()

# Input
st.markdown(
    '<div class="section-title">📝 Enter Your Text</div>',
    unsafe_allow_html=True
)

input_text = st.text_area(
    "Write your sentence here",
    height=150,
    placeholder="Type your text here..."
)

# Language selection
st.markdown(
    '<div class="section-title">🌐 Choose Languages</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox(
        "Translate From",
        list(languages.keys())
    )

with col2:
    target = st.selectbox(
        "Translate To",
        list(languages.keys()),
        index=1
    )

# Translate
if st.button("✨ Translate Now", type="primary"):

    if not input_text.strip():
        st.warning("Please enter some text.")

    elif source == target:
        st.warning("Please select different languages.")

    else:
        try:
            with st.spinner("Translating your text..."):

                result = translate_text(
                    input_text,
                    languages[source],
                    languages[target]
                )

                st.session_state.result = result

        except Exception as error:
            st.error(f"Translation failed: {error}")

# Output
st.divider()

st.markdown(
    '<div class="section-title">💬 Translation Result</div>',
    unsafe_allow_html=True
)

if st.session_state.result:

    st.text_area(
        "Translated text",
        value=st.session_state.result,
        height=130,
        disabled=True
    )

    st.caption("Use the copy icon in the code block to copy your result.")

    st.code(
        st.session_state.result,
        language=None
    )

else:
    st.info("Your translated text will appear here.")

# Clear
if st.button("🗑️ Clear Translation"):
    st.session_state.result = ""
    st.rerun()

st.divider()

st.markdown(
    '<div class="footer">Made with ❤️ | CodeAlpha AI Internship Project</div>',
    unsafe_allow_html=True
)
