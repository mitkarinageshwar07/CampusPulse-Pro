import streamlit as st
import PyPDF2
import re
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime

# Page Configuration
st.set_page_config(
    page_title="CampusPulse Pro | Placement Intelligence Engine",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Modern Styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #1E3A8A 0%, #3B82F6 100%);
        padding: 25px;
        border-radius: 12px;
        color: white;
        margin-bottom: 20px;
    }
    .main-header h1 { color: white; margin: 0; font-size: 2.2rem; }
    .main-header p { color: #E0E7FF; margin: 5px 0 0 0; font-size: 1.05rem; }
    .insight-box {
        background-color: #F8FAFC;
        border-left: 5px solid #2563EB;
        padding: 15px;
        border-radius: 6px;
        margin-bottom: 12px;
    }
</style>
""", unsafe_allow_html=True)

# Domain-Categorized Skill Taxonomy
SKILL_DOMAINS = {
    "Programming & Core": {"python", "java", "c++", "c", "javascript", "typescript", "oop", "data structures", "algorithms"},
    "Web & Cloud": {"react", "node.js", "html", "css", "rest api", "fastapi", "flask", "django", "streamlit", "aws", "azure", "docker", "git", "github", "linux"},
    "Data & AI": {"sql", "mysql", "postgresql", "mongodb", "machine learning", "deep learning", "data analysis", "pandas", "numpy", "tensorflow", "pytorch", "power bi", "tableau", "excel"},
    "Hardware & IoT": {"embedded systems", "iot", "vhdl", "verilog", "matlab", "microcontrollers", "arduino", "raspberry pi", "pcb", "fpga", "sensors"}
}

ALL_SKILLS = set().union(*SKILL_DOMAINS.values())

IMPACT_VERBS = {
    "developed", "engineered", "architected", "optimized", "automated", "deployed",
    "designed", "implemented", "reduced", "increased", "built", "spearheaded", "integrated"
}

INTERVIEW_BANK = {
    "python": ("Technical", "Explain memory management in Python and the difference between deep copy and shallow copy."),
    "sql": ("Database", "How do indexes improve query performance, and when can indexing slow down a database?"),
    "react": ("Frontend", "Explain the Virtual DOM reconciliation process and how useMemo prevents unnecessary re-renders."),
    "machine learning": ("AI/ML", "Compare Precision vs. Recall. Which metric matters more in fraud detection and why?"),
    "data structures": ("Core CS", "When would you choose a Hash Map over a Balanced Binary Search Tree?"),
    "git": ("DevOps", "Walk through how you resolve a merge conflict and the difference between git fetch and git pull."),
    "aws": ("Cloud", "How would you design a highly available web app architecture using EC2, Load Balancers, and RDS?"),
    "embedded systems": ("Hardware", "Explain SPI vs. I2C communication protocols in terms of speed, wiring, and use cases."),
    "iot": ("IoT", "How do you secure an IoT device pipeline from sensor node to cloud dashboard?"),
    "docker": ("DevOps", "What is the difference between a Docker Image and a Container, and how do multi-stage builds reduce size?")
}

SAMPLE_RESUME = """
Nageshwar Mitkari
Electronics & Telecommunication Engineering Undergraduate
Skills: Python, C++, Embedded Systems, IoT, Arduino, Raspberry Pi, Git, GitHub, SQL, HTML, CSS, Data Structures.
Projects:
1. Smart Campus Energy Monitor: Built an IoT-based power monitoring node using ESP32 and sensors, reducing idle lab power consumption by 18%.
2. Automated Attendance System: Developed a Python and SQL backend to track student attendance across 6 subjects with automated alerts.
Experience: Technical Member at Google Developer Groups (GDG) Campus Chapter; organized coding workshops for 150+ students.
"""

SAMPLE_JD = """
Role: Software & IoT Systems Engineer Intern
Requirements:
- Strong programming skills in Python, C++, and Data Structures.
- Experience with Embedded Systems, IoT protocols, and Microcontrollers (Arduino/Raspberry Pi).
- Familiarity with SQL databases, REST API, Docker, Linux, and Git/GitHub.
- Knowledge of Machine Learning or Data Analysis is a strong plus.
"""

def extract_text_from_pdf(uploaded_file):
    reader = PyPDF2.PdfReader(uploaded_file)
    return "\n".join([page.extract_text() or "" for page in reader.pages])

def clean_text(text):
    return re.sub(r'[^a-z0-9+#.\s%]', ' ', text.lower())

def extract_skills(text):
    cleaned = clean_text(text)
    return {skill for skill in ALL_SKILLS if re.search(r'\b' + re.escape(skill) + r'\b', cleaned)}

def evaluate_resume_depth(text):
    cleaned = clean_text(text)
    words = cleaned.split()
    verbs_found = {v for v in IMPACT_VERBS if re.search(r'\b' + v + r'\b', cleaned)}
    metrics_found = re.findall(r'\b\d+%|\b\d+\+', text)
    
    verb_score = min((len(verbs_found) / 5) * 100, 100)
    metric_score = min((len(metrics_found) / 3) * 100, 100)
    structure_score = 100 if all(k in cleaned for k in ["project", "skill"]) and len(words) > 60 else 60
    
    return round((verb_score * 0.5) + (metric_score * 0.5), 1), structure_score, verbs_found, metrics_found

def create_gauge_chart(score):
    color = "#10B981" if score >= 75 else ("#F59E0B" if score >= 50 else "#EF4444")
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Overall Placement Readiness", 'font': {'size': 18}},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': color},
            'steps': [
                {'range': [0, 50], 'color': "#FEE2E2"},
                {'range': [50, 75], 'color': "#FEF3C7"},
                {'range': [75, 100], 'color': "#D1FAE5"}
            ],
        }
    ))
    fig.update_layout(height=280, margin=dict(l=20, r=20, t=50, b=20))
    return fig

def create_radar_chart(resume_skills, jd_skills):
    categories = list(SKILL_DOMAINS.keys())
    r_scores, j_scores = [], []
    for cat in categories:
        domain_set = SKILL_DOMAINS[cat]
        j_in_cat = jd_skills.intersection(domain_set)
        r_in_cat = resume_skills.intersection(domain_set)
        if len(j_in_cat) > 0:
            j_scores.append(100)
            r_scores.append(round((len(r_in_cat.intersection(j_in_cat)) / len(j_in_cat)) * 100, 1))
        else:
            j_scores.append(40)
            r_scores.append(min(len(r_in_cat) * 35, 100))

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(r=j_scores, theta=categories, fill='toself', name='JD Requirement', line_color='#94A3B8'))
    fig.add_trace(go.Scatterpolar(r=r_scores, theta=categories, fill='toself', name='Your Profile', line_color='#2563EB'))
    fig.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 100])), height=300, margin=dict(l=40, r=40, t=30, b=30))
    return fig

# Sidebar Controls
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/graduation-cap.png", width=64)
    st.title("CampusPulse Pro")
    st.caption("AI-Driven Placement & Career Ecosystem")
    st.divider()
    
    if st.button("⚡ Load Sample Demo Data", use_container_width=True):
        st.session_state["demo_resume"] = SAMPLE_RESUME.strip()
        st.session_state["demo_jd"] = SAMPLE_JD.strip()
        st.success("Demo data loaded! Click 'Run Deep Analysis'.")
    
    st.divider()
    st.markdown("### Scoring Weights")
    st.markdown("- **50%** Technical Skill Alignment\n- **30%** Project Impact & Metrics\n- **20%** Resume Structure & Depth")

# Main Banner
st.markdown("""
<div class="main-header">
    <h1>🚀 CampusPulse Pro: Placement Intelligence Engine</h1>
    <p>Multi-dimensional ATS scoring, domain skill radar, impact bullet optimization, and automated 7-day upskilling roadmaps.</p>
</div>
""", unsafe_allow_html=True)

# Input Section
col1, col2 = st.columns(2)
with col1:
    st.subheader("📄 1. Candidate Resume")
    mode = st.radio("Input Source:", ["Paste Text", "Upload PDF"], horizontal=True)
    resume_text = ""
    if mode == "Upload PDF":
        pdf_file = st.file_uploader("Choose PDF Resume", type=["pdf"])
        if pdf_file:
            resume_text = extract_text_from_pdf(pdf_file)
            st.success("PDF parsed successfully.")
    else:
        resume_text = st.text_area(
            "Paste Resume Content:",
            value=st.session_state.get("demo_resume", ""),
            height=230,
            placeholder="Paste your skills, projects, internships, and achievements..."
        )

with col2:
    st.subheader("🎯 2. Target Job Description")
    jd_text = st.text_area(
        "Paste Company Job Description:",
        value=st.session_state.get("demo_jd", ""),
        height=275,
        placeholder="Paste the job requirements, preferred skills, and role responsibilities..."
    )

# Trigger Analysis
if st.button("🔍 Run Deep Placement Analysis", type="primary", use_container_width=True):
    if not resume_text.strip() or not jd_text.strip():
        st.warning("⚠️ Please enter both a Resume and a Job Description (or click 'Load Sample Demo Data' in the sidebar).")
    else:
        resume_skills = extract_skills(resume_text)
        jd_skills = extract_skills(jd_text)
        matched = resume_skills.intersection(jd_skills)
        missing = jd_skills - resume_skills

        skill_match_pct = round((len(matched) / len(jd_skills)) * 100, 1) if jd_skills else 65.0
        impact_score, structure_score, verbs_found, metrics_found = evaluate_resume_depth(resume_text)
        
        overall_score = round((skill_match_pct * 0.50) + (impact_score * 0.30) + (structure_score * 0.20), 1)

        st.divider()
        
        # Top Visual Dashboard
        v1, v2 = st.columns(2)
        with v1:
            st.plotly_chart(create_gauge_chart(overall_score), use_container_width=True)
        with v2:
            st.plotly_chart(create_radar_chart(resume_skills, jd_skills), use_container_width=True)

        # KPI Cards
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Weighted Readiness", f"{overall_score}%")
        k2.metric("Skill Match", f"{skill_match_pct}%", f"{len(matched)}/{len(jd_skills)} skills")
        k3.metric("Impact & Metrics Score", f"{impact_score}%", f"{len(metrics_found)} quantified results")
        k4.metric("Missing Skills", len(missing), "Action items", delta_color="inverse")

        # Interactive Tabs for Deep Insights
        tab1, tab2, tab3, tab4 = st.tabs([
            "🧩 Skill Gap Analysis",
            "✍️ Resume Bullet Optimizer",
            "🗓️ 7-Day Upskilling Roadmap",
            "🎤 Mock Interview Simulator"
        ])

        with tab1:
            c1, c2 = st.columns(2)
            with c1:
                st.markdown("#### ✅ Verified Matching Skills")
                if matched:
                    st.success(", ".join([s.upper() for s in sorted(matched)]))
                else:
                    st.write("No exact matches found.")
            with c2:
                st.markdown("#### ❌ Critical Missing Skills")
                if missing:
                    st.error(", ".join([s.upper() for s in sorted(missing)]))
                else:
                    st.success("Zero skill gaps! You match every technical requirement.")

        with tab2:
            st.markdown("#### 💡 Impact & Action-Verb Diagnostics")
            st.write(f"**Strong Action Verbs Detected ({len(verbs_found)}):** {', '.join(sorted(verbs_found)) if verbs_found else 'None — add words like Engineered, Automated, Optimized'}")
            st.write(f"**Quantified Metrics Detected ({len(metrics_found)}):** {', '.join(metrics_found) if metrics_found else 'None — add numbers like 20% faster, 150+ users'}")
            
            st.markdown("#### 🚀 Recommended Bullet Upgrades for Your Target Role")
            top_missing = list(missing)[:2] if missing else ["system performance", "deployment"]
            st.markdown(f"""
            <div class="insight-box">
                <strong>Before (Generic):</strong> Worked on a project using {list(matched)[0].upper() if matched else 'Python'} for data processing.<br>
                <strong>After (High-Impact ATS Ready):</strong> Engineered an automated pipeline using <b>{list(matched)[0].upper() if matched else 'Python'}</b> and <b>{top_missing[0].upper()}</b>, reducing processing latency by <b>30%</b> across 500+ test records.
            </div>
            """, unsafe_allow_html=True)

        with tab3:
            st.markdown("#### 📅 Personalized 7-Day Preparation Sprint")
            focus_list = list(missing) if missing else list(matched)
            roadmap_data = []
            for day in range(1, 8):
                skill_focus = focus_list[(day - 1) % len(focus_list)].upper() if focus_list else "CORE DSA"
                task = (
                    f"Learn core architecture & syntax of {skill_focus}" if day <= 2 else
                    f"Build a mini hands-on module integrating {skill_focus}" if day <= 4 else
                    f"Add {skill_focus} project bullet to resume & solve 5 interview problems" if day <= 6 else
                    "Full mock interview & final ATS re-verification"
                )
                roadmap_data.append({"Day": f"Day {day}", "Focus Area": skill_focus, "Actionable Deliverable": task})
            st.dataframe(pd.DataFrame(roadmap_data), use_container_width=True, hide_index=True)

        with tab4:
            st.markdown("#### 🎯 Role-Specific Technical Questions")
            priority_skills = list(missing) + list(matched)
            shown = 0
            report_questions = []
            for s in priority_skills:
                if s in INTERVIEW_BANK and shown < 5:
                    domain_tag, q_text = INTERVIEW_BANK[s]
                    with st.expander(f"Q{shown+1}: [{s.upper()} | {domain_tag}] {q_text}", expanded=(shown == 0)):
                        st.info("💡 **Pro Tip:** Structure your answer using the STAR method (Situation, Task, Action, Result) and reference a real project.")
                    report_questions.append(f"[{s.upper()}] {q_text}")
                    shown += 1

        # Download Full Executive Report
        st.divider()
        report_txt = f"""CAMPUSPULSE PRO - EXECUTIVE PLACEMENT REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}
------------------------------------------------------------
Overall Weighted Readiness Score: {overall_score}%
Technical Skill Match: {skill_match_pct}%
Project Impact Score: {impact_score}%

MATCHED SKILLS: {', '.join([s.upper() for s in sorted(matched)])}
MISSING SKILLS: {', '.join([s.upper() for s in sorted(missing)])}

TOP INTERVIEW QUESTIONS:
""" + "\n".join([f"- {q}" for q in report_questions])

        st.download_button(
            label="📥 Download Complete Executive Report (.txt)",
            data=report_txt,
            file_name="CampusPulse_Pro_Report.txt",
            mime="text/plain",
            use_container_width=True
        )
