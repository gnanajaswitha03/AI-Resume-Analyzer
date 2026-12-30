
import streamlit as st
import pandas as pd
import re
from pypdf import PdfReader
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from io import BytesIO


# PAGE CONFIGURATION

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# LAVENDER UI DESIGN

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg, #f8f4ff, #f0eaff, #fff5fb
    );
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1 {
    color: #7041a6 !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #7041a6 !important;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg, #e8d9ff, #f5eaff, #fce9f5
    );
}

section[data-testid="stSidebar"] h1 {
    color: #713da3 !important;
}

.stButton > button {
    background: linear-gradient(
        90deg, #9b5de5, #c77dff
    );
    color: white !important;
    border: none;
    border-radius: 12px;
    padding: 12px 24px;
    font-weight: bold;
}

.stButton > button:hover {
    background: #7b2cbf;
    color: white !important;
}

div[data-testid="stMetric"] {
    background: linear-gradient(
        135deg, #ffffff, #f4eaff
    );
    padding: 22px;
    border-radius: 18px;
    border: 1px solid #dfc5f5;
    box-shadow: 0 4px 12px rgba(130,70,180,0.10);
}

.stTextArea textarea {
    background-color: white;
    border: 1px solid #d7b8f0;
    border-radius: 12px;
}

.stProgress > div > div > div > div {
    background: linear-gradient(
        90deg, #9b5de5, #f15bb5
    );
}

.stDownloadButton > button {
    background: linear-gradient(
        90deg, #845ec2, #d65db1
    );
    color: white !important;
    border-radius: 12px;
    border: none;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

def open_resume_analysis():
    st.session_state.navigation = "Resume Analysis"

# SIDEBAR NAVIGATION

st.sidebar.title("💜 Resume Analyzer")

st.sidebar.markdown("### Navigation")

page = st.sidebar.radio(
    "Choose a page",
    [
        "Home",
        "Resume Analysis"
    ],
    key="navigation"
)

st.sidebar.markdown("---")

st.sidebar.info(
    "Your smart companion for career growth!"
)


# HOME PAGE

if page == "Home":

    st.title("✨ AI Resume Analyzer")

    st.subheader(
        "Your smart companion for career growth 💜"
    )

    st.write(
        "Analyze your resume, discover your skills "
        "and explore your job opportunities."
    )

    st.divider()

    st.subheader("Welcome to Your Career Assistant!")

    st.write(
        "Our application helps you understand your resume "
        "and compare your skills with job requirements."
    )

    
    col1, col2, col3 = st.columns(3)

    with col1:
        st.button(
            "📄 Resume Upload",
            use_container_width=True,
            on_click=open_resume_analysis
        )

    with col2:
        st.button(
            "🔍 Skill Detection",
            use_container_width=True,
            on_click=open_resume_analysis
        )

    with col3:
        st.button(
            "💼 Job Matching",
            use_container_width=True,
            on_click=open_resume_analysis
        )


    st.markdown("### 🚀 What can you do?")

    st.write("📄 Upload your PDF resume.")
    st.write("🔍 Discover your existing skills.")
    st.write("💼 Compare your resume with job descriptions.")
    st.write("📊 View your job match percentage.")
    st.write("💡 Get improvement suggestions.")
    st.write("📥 Download your analysis report.")

    st.info(
        "Select Resume Analysis from the sidebar to get started!"
    )


# RESUME ANALYSIS PAGE

elif page == "Resume Analysis":

    st.title("📄 Resume Analysis")

    st.write(
        "Upload your resume and discover your professional skills!"
    )

    uploaded_file = st.file_uploader(
        "Upload your Resume",
        type=["pdf"]
    )

    if uploaded_file is not None:

        reader = PdfReader(uploaded_file)

        resume_text = ""

        for page_number in reader.pages:
            resume_text += page_number.extract_text() or ""

        st.success("Resume uploaded successfully!")

        st.subheader("📃 Your Resume Content")

        st.text_area(
            "Extracted Text",
            resume_text,
            height=200
        )

        # SKILL EXTRACTION

        st.subheader("🔍 Skills Detected")

        skills = [
            "Python",
            "Java",
            "C",
            "C++",
            "SQL",
            "HTML",
            "CSS",
            "JavaScript",
            "React",
            "Machine Learning",
            "Data Science",
            "Communication",
            "Leadership",
            "Problem Solving",
            "Git",
            "GitHub",
            "Excel"
        ]

        found_skills = []

        resume_lower = resume_text.lower()

        for skill in skills:

            pattern = (
                r"(?<![a-z0-9])"
                + re.escape(skill.lower())
                + r"(?![a-z0-9])"
            )

            if re.search(pattern, resume_lower):
                found_skills.append(skill)

        if found_skills:

            st.success("Skills identified successfully!")

            for skill in found_skills:
                st.write("✅", skill)

        else:
            st.warning("No matching skills found.")

        # JOB DESCRIPTION COMPARISON

        st.divider()

        st.subheader("💼 Job Description Analysis")

        job_description = st.text_area(
            "Paste the Job Description Here",
            height=200,
            placeholder="Enter the job requirements here..."
        )

        if st.button("Compare Resume with Job"):

            if job_description.strip():

                job_lower = job_description.lower()

                required_skills = []

                for skill in skills:

                    pattern = (
                        r"(?<![a-z0-9])"
                        + re.escape(skill.lower())
                        + r"(?![a-z0-9])"
                    )

                    if re.search(pattern, job_lower):
                        required_skills.append(skill)

                matching_skills = []

                missing_skills = []

                for skill in required_skills:

                    if skill in found_skills:
                        matching_skills.append(skill)

                    else:
                        missing_skills.append(skill)

                if required_skills:

                    score = (
                        len(matching_skills)
                        / len(required_skills)
                    ) * 100

                    # DASHBOARD

                    st.subheader("📊 Resume Match Dashboard")

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.metric(
                            "Match Score",
                            f"{score:.2f}%"
                        )

                    with col2:
                        st.metric(
                            "Matching Skills",
                            len(matching_skills)
                        )

                    with col3:
                        st.metric(
                            "Missing Skills",
                            len(missing_skills)
                        )

                    st.write("### Match Progress")

                    st.progress(score / 100)

                    st.write(
                        f"Your resume matches {score:.2f}% "
                        "of the identified job requirements."
                    )

                    # SKILL COMPARISON CHART

                    st.write("### Skills Comparison Chart")

                    chart_data = pd.DataFrame({
                        "Skills": [
                            "Matching Skills",
                            "Missing Skills"
                        ],
                        "Count": [
                            len(matching_skills),
                            len(missing_skills)
                        ]
                    })

                    st.bar_chart(
                        chart_data,
                        x="Skills",
                        y="Count",
                        color="#9b5de5"
                    )

                    # MATCHING SKILLS

                    st.subheader("✅ Matching Skills")

                    if matching_skills:
                        st.write(
                            ", ".join(matching_skills)
                        )
                    else:
                        st.write("No matching skills found.")

                    # MISSING SKILLS

                    st.subheader("❌ Missing Skills")

                    if missing_skills:
                        st.write(
                            ", ".join(missing_skills)
                        )
                    else:
                        st.success(
                            "All identified skills match!"
                        )

                    # IMPROVEMENT SUGGESTIONS

                    st.subheader(
                        "💡 Resume Improvement Suggestions"
                    )

                    suggestions = {
                        "Python": "Practise Python programming and build projects.",
                        "Java": "Improve Java and OOP concepts.",
                        "SQL": "Practise SQL queries and database management.",
                        "HTML": "Learn HTML page structure and elements.",
                        "CSS": "Improve web page styling using CSS.",
                        "JavaScript": "Learn JavaScript and interactive web development.",
                        "React": "Build frontend applications using React.",
                        "Machine Learning": "Learn ML algorithms and build ML projects.",
                        "Data Science": "Practise data analysis using Python and Pandas.",
                        "Git": "Learn Git commands and version control.",
                        "GitHub": "Upload and manage projects on GitHub.",
                        "Excel": "Practise Excel formulas and data analysis."
                    }

                    if missing_skills:

                        st.write(
                            "Focus on learning these skills:"
                        )

                        for skill in missing_skills:

                            if skill in suggestions:

                                st.write(
                                    "📌",
                                    skill,
                                    "-",
                                    suggestions[skill]
                                )

                    else:

                        st.success(
                            "Your resume covers all identified job skills!"
                        )

                    st.info(
                        "Tip: Add relevant projects and practical "
                        "experience to demonstrate your skills."
                    )

                    # PDF REPORT DOWNLOAD

                    st.subheader("📥 Download Your Report")

                    pdf_buffer = BytesIO()

                    pdf = canvas.Canvas(
                        pdf_buffer,
                        pagesize=letter
                    )

                    pdf.setFont("Helvetica-Bold", 18)

                    pdf.drawString(
                        50, 750,
                        "AI Resume Analysis Report"
                    )

                    pdf.setFont("Helvetica", 12)

                    pdf.drawString(
                        50, 710,
                        f"Job Match Score: {score:.2f}%"
                    )

                    pdf.drawString(
                        50, 680,
                        f"Required Skills: {len(required_skills)}"
                    )

                    pdf.drawString(
                        50, 650,
                        f"Matching Skills: {len(matching_skills)}"
                    )

                    pdf.drawString(
                        50, 620,
                        f"Missing Skills: {len(missing_skills)}"
                    )

                    y = 580

                    pdf.setFont("Helvetica-Bold", 13)

                    pdf.drawString(
                        50, y, "Matching Skills:"
                    )

                    y -= 25

                    pdf.setFont("Helvetica", 11)

                    for skill in matching_skills:

                        pdf.drawString(
                            60, y, "- " + skill
                        )

                        y -= 20

                    y -= 15

                    pdf.setFont("Helvetica-Bold", 13)

                    pdf.drawString(
                        50, y, "Missing Skills:"
                    )

                    y -= 25

                    pdf.setFont("Helvetica", 11)

                    for skill in missing_skills:

                        pdf.drawString(
                            60, y, "- " + skill
                        )

                        y -= 20

                    pdf.save()

                    st.download_button(
                        label="📥 Download Analysis Report",
                        data=pdf_buffer.getvalue(),
                        file_name="Resume_Analysis_Report.pdf",
                        mime="application/pdf"
                    )

                else:

                    st.warning(
                        "No recognized skills found in the job description."
                    )

            else:

                st.warning(
                    "Please enter a job description."
                )


# ABOUT PROJECT PAGE

# elif page == "About Project":

#     st.title("About Our Project")

#     st.write(
#         "AI Resume Analyzer is a Python-based application "
#         "that helps users analyze their resumes and compare "
#         "their skills with job requirements."
#     )

#     st.divider()

#     st.subheader("Technologies Used To build this Application")

#     st.write("Python")
#     st.write("Streamlit")
#     st.write("PyPDF")
#     st.write("Pandas")
#     st.write("Data Visualization")
#     st.write("ReportLab")

#     st.divider()

#     st.subheader("✨ Main Features")

#     st.write("Resume PDF Upload")
#     st.write("Resume Text Extraction")
#     st.write("Automatic Skill Detection")
#     st.write("Job Description Comparison")
#     st.write("Resume Match Score")
#     st.write("Skills Comparison Chart")
#     st.write("Improvement Suggestions")
#     st.write("PDF Report Download")

#     st.divider()

#     st.subheader("🎯 Project Objective")

#     st.write(
#         "The main objective is to help job seekers "
#         "understand their skills, identify skill gaps "
#         "and improve their resumes for job opportunities."
#     )

#     st.success(
#         "Thank you for exploring AI Resume Analyzer! 💜"
#     )
