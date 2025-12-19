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
        st.error(f"שגיאה בקריאת הקובץ: {e}")
        return None


# הגדרת עיצוב הדף
st.set_page_config(page_title="AI Career Coach", page_icon="💼", layout="wide")

st.title("💼 AI Career Coach (Fast Mode ⚡)")
st.write("מערכת מהירה לניתוח והתאמת קורות חיים למשרה.")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 קורות החיים שלך (PDF)")
    uploaded_file = st.file_uploader("גרור לכאן את קובץ ה-PDF", type="pdf")

    cv_text = ""
    if uploaded_file is not None:
        with st.spinner("קורא את הקובץ..."):
            cv_text = extract_text_from_pdf(uploaded_file)
            if cv_text:
                st.success("הקובץ נקרא בהצלחה! ✅")
                with st.expander("הצג טקסט שחולץ"):
                    st.text(cv_text)

with col2:
    st.subheader("🎯 תיאור המשרה")
    job_text = st.text_area("הדבק כאן את דרישות המשרה", height=300)

st.divider()

if st.button("נתח התאמה למשרה 🚀", type="primary", use_container_width=True):

    if not cv_text or not job_text:
        st.warning("חסר מידע! נא להעלות קובץ PDF ולהדביק את תיאור המשרה.")
    else:
        st.subheader("תוצאות הניתוח:")
        # יצירת קופסה ריקה שתתמלא לאט לאט
        result_container = st.empty()
        full_response = ""

        try:
            prompt = f"""
            Act as an expert technical recruiter.
            Compare the CV to the Job Description.

            CV Content:
            {cv_text}

            Job Description:
            {job_text}

            Provide a response in Hebrew (עברית):
            1. Match Score (0-100).
            2. Missing Skills (List 3-5).
            3. Improvement Tips.
            """

            # שינוי 1: שימוש במודל gemma:2b המהיר יותר
            # שינוי 2: הוספת stream=True כדי לקבל תשובה בחלקים
            stream = ollama.chat(
                model='gemma:2b',
                messages=[{'role': 'user', 'content': prompt}],
                stream=True
            )

            # לולאה שמדפיסה את המילים בזמן אמת
            for chunk in stream:
                token = chunk['message']['content']
                full_response += token
                # עדכון המסך בכל פעם שמגיעה מילה חדשה
                result_container.markdown(full_response + "▌")

            # הדפסה סופית בלי הסמן המהבהב
            result_container.markdown(full_response)

        except Exception as e:
            st.error(f"הייתה בעיה: {e}")
            st.info("אם המודל gemma:2b לא נמצא, הרץ בטרמינל: ollama run gemma:2b")