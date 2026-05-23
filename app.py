import streamlit as st
from review_engine import review_code
from report_generator import generate_report

st.title("📘 Student Repo Review Bot")

st.write("Upload Python, Java, or Text files for review")

uploaded_file = st.file_uploader(
    "Upload Code File",
    type=["py", "java", "txt"]
)

if uploaded_file is not None:

    content = uploaded_file.read().decode("utf-8")

    st.subheader("📄 Code Preview")

    st.code(content)

    st.success("File uploaded successfully!")

    # Review Section
    issues = review_code(content)

    st.subheader("🔍 Review Results")

    if issues:

        for issue in issues:
            st.warning(issue)

    else:
        st.success("No major issues found")


       
    report = generate_report(uploaded_file.name, issues)

    st.download_button(
        label="📥 Download Report",
        data=report,
        file_name="review_report.txt",
        mime="text/plain"
    )