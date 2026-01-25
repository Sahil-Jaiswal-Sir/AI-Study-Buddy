import os, re
import streamlit as st
from dotenv import load_dotenv
from llm_client import llm_answer

load_dotenv()

st.set_page_config(page_title="AI Study Buddy", layout="wide")
st.title("Drona - AI Study Buddy")
st.markdown("---")

# Session Profile
if "study_profile" not in st.session_state:
    st.session_state.study_profile = {
        "goals": "Score 80%+ in board exams",
        "subjects": "Mathematics, Database, Python",
        "level": "Beginner",
        "routine": "2 hours daily in evening",
        "exams": "Midterm in March, Finals in June",
    }

# Sidebar for Study Profile
with st.sidebar:
    st.subheader("Study Profile")
    goals = st.text_area("Learning Goals", st.session_state.study_profile["goals"])
    subjects = st.text_area("Subjects", st.session_state.study_profile["subjects"])
    level = st.selectbox("Current Level", ["Beginner", "Intermediate", "Advanced"], index = ["Beginner", "Intermediate", "Advanced"].index(st.session_state.study_profile["level"]))
    routine = st.text_area("Study Routine", st.session_state.study_profile["routine"])
    exams = st.text_area("Exam Dates", st.session_state.study_profile["exams"])
    
    if st.button("Update Profile"):
        st.session_state.study_profile = {
            "goals": goals,
            "subjects": subjects,
            "level": level,
            "routine": routine,
            "exams": exams,
        }
        st.success("Profile updated!")

# Tabbed Interface
tab1, tab2, tab3 = st.tabs(["Explain & Plan", "Summarize & Quiz", "Ask Doubt",])

# Tab 1: Explain & Plan
with tab1:
    st.subheader("Topic Explanations + Mini Study Plan")
    topic = st.text_input("Topic (e.g. Python Functions, Recursion)")
    extra = st.text_area("Extra requirements (optional)", placeholder="Explain with real-life example, assume I am a beginner, etc.")

    if st.button("Generate Explanation & Plan"):
        if not topic:
            st.warning("Please enter a topic first.")
        else:
            profile = st.session_state.study_profile
            prompt = f"""
You are a friendly tutor.
            
Student Profile:
- Goals: {profile["goals"]}
- Subjects: {profile["subjects"]}
- Level: {profile["level"]}
- Routine: {profile["routine"]}
- Exams: {profile["exams"]}

Task:
1. Explain the topic "{topic}" in very simple words.
2. Give 5 key bullet points to remember.
3. Create a mini study plan for just this topic.
4. Add 1 real-life example or analogy.

Extra requirements from student: {extra if extra else "None"}.
Use headings and bullet points.
"""

            with st.spinner("Generating..."):
                answer = llm_answer(prompt)
            st.markdown(answer)

# Tab 2: Summarize & Quiz
with tab2:
    st.subheader("Summarize Study Material + Generate Quiz")
    notes = st.text_area("Paste your study notes or textbook text here")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Generate Summary"):
            if not notes:
                st.warning("Please paste your notes first.")
            else:
                prompt = f"""
You are a study assistant.

Summarize the following notes in:
- 5 short bullet points
- 1 short paragraph in simple words

Notes:
{notes}
"""
                with st.spinner("Generating summary..."):
                    summary = llm_answer(prompt)
                st.subheader("Summary")
                st.markdown(summary)
    
    with col2:
        num_q = st.slider("Number of MCQs", 3, 15, 5)
        if st.button("Generate Quiz"):
            if not notes:
                st.warning("Please paste your notes first.")
            else:
                prompt = f"""
You are a school teacher.

From these notes, create {num_q} multiple-choice questions.

For each question include:
- Question text
- Options A, B, C, D
- Clearly mark the correct answer.

Notes:
{notes}
"""
                with st.spinner("Generating quiz..."):
                    quiz = llm_answer(prompt)
                st.subheader("Quiz")
                st.markdown(quiz)

# Tab 3: Ask Doubt
with tab3:
    st.subheader("Ask Any Doubt")
    q = st.text_input("Enter your question or doubt here")
    if st.button("Get Help"):
        if not q:
            st.warning("Please enter your doubt first.")
        else:
            profile = st.session_state.study_profile
            prompt = f"""
You are a tutor explaining in simple words.

Student Profile: {profile}

Student Doubt: {q}

Answer:
- Very simple langauge
- Short paragraphs
- Use 1 small example if possible
"""
            with st.spinner("Generating answer..."):
                ans = llm_answer(prompt)
            st.subheader("Answer")
            st.markdown(ans)

# Footer section
st.markdown("---")
st.markdown("Developed by Sahil Jaiswal | Powered by Hugging Face LLMs")
