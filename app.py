import streamlit as st
import ollama
import pypdf


def extract_text_from_pdf(uploaded_file):
    try:
        pdf_reader = pypdf.PdfReader(uploaded_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() or ""
        return text
    except Exception as e:
        st.error(f"Error reading PDF: {e}")
        return None


# Page Configuration
st.set_page_config(page_title="AI Career Coach", page_icon="💼", layout="wide")

# --- Custom CSS (Only for centering the title) ---
st.markdown("""
<style>
    /* Center the main title */
    h1 {
        text-align: center;
        color: #2e86c1;
    }

    /* Hide the Streamlit deploy button/footer for a cleaner look */
    header {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)
# --------------------------------------------------

st.title("💼 AI Career Coach (Fast Mode ⚡)")
st.write("<h5 style='text-align: center;'>Upload your CV, add a Job Description, and get instant feedback.</h5>",
         unsafe_allow_html=True)

st.divider()

# Layout: Left column for CV, Right column for Job Description
col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Your CV (PDF)")
    uploaded_file = st.file_uploader("Drag & Drop your PDF here", type="pdf")

    cv_text = ""
    if uploaded_file is not None:
        with st.spinner("Reading file..."):
            cv_text = extract_text_from_pdf(uploaded_file)
            if cv_text:
                st.success("CV uploaded successfully! ✅")

with col2:
    st.subheader("🎯 Job Description")
    job_text = st.text_area("Paste the JD here (LinkedIn / Glassdoor)", height=300)

st.divider()

# Action Button
if st.button("Analyze Match 🚀", type="primary", use_container_width=True):

    if not cv_text or not job_text:
        st.warning("⚠️ Please upload a CV and paste a Job Description first.")
    else:
        st.subheader("💡 Analysis Results")
        result_container = st.empty()
        full_response = ""

        try:
            # Strict prompt for structured English output
            prompt = f"""
            Act as an expert Senior Technical Recruiter.
            Analyze the match between the candidate's CV and the Job Description.

            CV Content:
            {cv_text}

            Job Description:
            {job_text}

            Provide a strictly structured response:
            1. **Match Score**: (0-100%).
            2. **Key Missing Skills**: (List 3-5 critical skills missing from the CV).
            3. **Improvement Tips**: (Actionable advice to tailor the CV for this specific role).
            4. **Final Verdict**: (One sentence summary: Strong Match / Potential Match / Low Match).

            Keep the tone professional and direct.
            """

            stream = ollama.chat(
                model='gemma:2b',
                messages=[{'role': 'user', 'content': prompt}],
                stream=True
            )

            for chunk in stream:
                token = chunk['message']['content']
                full_response += token
                result_container.markdown(full_response + "▌")

            # Final update without cursor
            result_container.markdown(full_response)

        except Exception as e:
            st.error(f"AI Error: {e}")