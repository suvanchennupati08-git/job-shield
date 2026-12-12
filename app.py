
import streamlit as st
from rules import check

st.set_page_config(page_title="Job Shield", page_icon="🛡️")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #180D2B, #39205E);
    color: white;
}
.stTextArea textarea {
    background-color: #2B1B45;
    color: white;
    border: 1px solid #A78BFA;
}
.stButton button {
    background: #8B5CF6;
    color: white;
    border-radius: 10px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

st.title("🛡️ JOB SHIELD")
st.caption("AI-Powered Job & Internship Scam Checker")

text = st.text_area("Paste the job posting or recruiter message", height=250)

if st.button("✨ Check Job") and text.strip():
    level, score, hits = check(text)
    st.subheader(f"Risk Level: {level} ({score}/100)")

    for reason, phrase in hits:
        st.write(f"⚠️ {reason}: {phrase}")

    if not hits:
        st.success("No common warning signs found.")

    st.info("Verify the company on its official website. Never pay to apply.")
