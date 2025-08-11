import streamlit as st
import requests

st.title("Sentiment Analyzer (Mistral)")


st.markdown("""
<style>
.stTextArea > div > div > textarea {
    font-family: monospace;
}
</style>
<script>
document.addEventListener('DOMContentLoaded', function() {
    const textAreas = document.querySelectorAll('textarea');
    textAreas.forEach(function(textarea) {
        textarea.addEventListener('keydown', function(e) {
            if (e.ctrlKey && e.key === 'Enter') {
                e.preventDefault();
                const buttons = document.querySelectorAll('button[kind="primary"]');
                if (buttons.length > 0) {
                    buttons[0].click();
                }
            }
        });
    });
});
</script>
""", unsafe_allow_html=True)

with st.form(key="sentiment_form"):
    text_input = st.text_area(
        "Enter your sentence here:", 
        height=100,
        help="Press Ctrl+Enter to analyze"
    )
    
    submit_button = st.form_submit_button("Analyze")
    
    if submit_button and text_input.strip():
        try:
            res = requests.post("http://localhost:8000/analyze/", data={"text": text_input})
            sentiment = res.json().get("sentiment", "Error")
            st.subheader("Predicted Sentiment:")
            st.write(sentiment)
        except requests.exceptions.ConnectionError:
            st.error("Could not connect to the backend server. Make sure it's running on http://localhost:8000")
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
    elif submit_button and not text_input.strip():
        st.warning("Please enter some text to analyze.")