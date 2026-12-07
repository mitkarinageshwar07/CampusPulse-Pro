# 🚀 CampusPulse Pro: AI Placement & Career Intelligence Engine

## 1. Chosen Vertical
**Campus Environment** — Student Career Development, Placement Preparation & Institutional Analytics.

## 2. Identified Problem
Engineering and college students frequently face rejection during campus placements because they rely on unoptimized, generic resumes. They lack visibility into how Applicant Tracking Systems (ATS) weight technical skills, project impact metrics, and domain readiness, leaving them without a structured upskilling plan before interviews.

## 3. Proposed Solution
**CampusPulse Pro** is an intelligent placement readiness and career optimization platform. It evaluates a student's resume against any target Job Description (JD) using a **multi-dimensional weighted scoring algorithm**, visualizes domain coverage via interactive radar and gauge charts, optimizes weak resume bullets, generates a personalized **7-day upskilling sprint**, and conducts tailored mock interview prep.

## 4. Approach & Logic
1. **Multi-Pillar Weighted Scoring Engine:**
   - **Technical Skill Alignment (50%):** Boundary-aware regex extraction across 4 engineering domains (*Programming & Core, Web & Cloud, Data & AI, Hardware & IoT*).
   - **Project Impact & Quantified Metrics (30%):** Evaluates action-verb density and numerical outcomes (e.g., `%` improvements, scale metrics).
   - **Resume Structure & Depth (20%):** Verifies section completeness and content depth.
2. **Domain Gap Radar Modeling:** Maps both candidate skills and JD requirements onto a 4-axis polar coordinate space to highlight exact domain deficiencies.
3. **Dynamic Sprint & Question Generator:** Prioritizes missing critical skills to auto-generate a 7-day study roadmap and domain-tagged interview questions.

## 5. Technology Stack
- **Language:** Python 3.10+
- **Application Framework:** Streamlit
- **Data Visualization:** Plotly (Interactive Gauge & Radar Charts)
- **Data Processing & NLP:** Pandas, PyPDF2, Regular Expressions (`re`)
- **Cloud Hosting:** Streamlit Community Cloud

## 6. Working Methodology
1. Launch the live web application.
2. Click **"Load Sample Demo Data"** in the sidebar for an instant 1-click walkthrough, or upload a PDF resume and paste a target Job Description.
3. Click **"Run Deep Placement Analysis"** to inspect the Weighted Readiness Gauge, 4-Axis Domain Radar, Skill Gap Matrix, Bullet Optimizer, 7-Day Roadmap, and Mock Interview Simulator.
4. Export the complete evaluation via **"Download Complete Executive Report"**.

### Local Installation
```bash
git clone <your-github-repo-url>
cd CampusPulse-Pro
pip install -r requirements.txt
streamlit run app.py
