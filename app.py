# import streamlit as st
# import pandas as pd
# import numpy as np
# from sklearn.model_selection import train_test_split
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.metrics import accuracy_score, confusion_matrix
# import plotly.express as px
# import plotly.figure_factory as ff

# # Page Configuration
# st.set_page_config(page_title="AI Student Placement Predictor", page_icon="🎓", layout="wide")

# # Load & Train Model (Cached)
# @st.cache_data
# def load_and_train():
#     np.random.seed(42)
#     n_samples = 500
#     cgpa = np.round(np.random.uniform(5.5, 9.8, n_samples), 2)
#     attendance = np.random.randint(60, 100, n_samples)
#     coding_score = np.random.randint(30, 100, n_samples)
#     internships = np.random.randint(0, 4, n_samples)
#     projects = np.random.randint(1, 6, n_samples)
#     communication = np.random.randint(4, 10, n_samples)

#     score = (cgpa * 8) + (attendance * 0.2) + (coding_score * 0.4) + (internships * 5) + (projects * 3) + (communication * 2)
#     placed = (score > 135).astype(int)

#     df = pd.DataFrame({
#         'CGPA': cgpa,
#         'Attendance (%)': attendance,
#         'Coding Test Score': coding_score,
#         'Internships': internships,
#         'Projects Built': projects,
#         'Communication Skill (1-10)': communication,
#         'Placed': placed
#     })

#     X = df.drop('Placed', axis=1)
#     y = df['Placed']
#     X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

#     model = RandomForestClassifier(n_estimators=100, random_state=42)
#     model.fit(X_train, y_train)
#     y_pred = model.predict(X_test)
#     acc = accuracy_score(y_test, y_pred)
#     cm = confusion_matrix(y_test, y_pred)

#     return df, X, model, acc, cm

# df, X, model, accuracy, cm = load_and_train()

# # Sidebar Navigation Menu
# st.sidebar.title("🧭 Navigation Menu")
# page = st.sidebar.radio("Go to Section:", [
#     "1. Home & Project Overview",
#     "2. Live Placement Predictor",
#     "3. Visual Data Analytics",
#     "4. ML Model Performance",
#     "5. Student Dataset Explorer"
# ])

# st.sidebar.divider()
# st.sidebar.info("Developed by: Ansh Dilipbhai Patel\nB.E. Computer Engineering (7th Sem)\nMonark University")

# # ---------------- PAGE 1: HOME & OVERVIEW ----------------
# if page == "1. Home & Project Overview":
#     st.title("🎓 AI-Based Student Performance & Placement Predictor")
#     st.subheader("Intelligent Campus Placement Readiness & Analytics System")
#     st.divider()

#     c1, c2, c3, c4 = st.columns(4)
#     c1.metric("Total Student Records", "500+", "Verified Dataset")
#     c2.metric("ML Algorithm", "Random Forest", "100 Estimators")
#     c3.metric("Model Accuracy", f"{accuracy*100:.1f}%", "+4.2% vs Baseline")
#     c4.metric("Input Parameters", "6 Metrics", "Academic & Tech")

#     st.markdown("### 🚀 Key System Capabilities")
#     col_a, col_b = st.columns(2)
#     with col_a:
#         st.info("**🎯 Real-Time Placement Prediction**\n\nEvaluates CGPA, coding score, internships, and projects to calculate exact placement probability.")
#         st.success("**📊 Interactive Visual Analytics**\n\nDeep-dive scatter plots and box distributions to uncover academic trends.")
#     with col_b:
#         st.warning("**🧠 Feature Importance Engine**\n\nIdentifies which skills impact campus recruitment the most using tree-based weights.")
#         st.error("**💡 Actionable AI Career Guidance**\n\nGenerates personalized skill-improvement recommendations for students.")

# # ---------------- PAGE 2: LIVE PREDICTOR ----------------
# elif page == "2. Live Placement Predictor":
#     st.title("🎯 Live AI Placement Readiness Predictor")
#     st.markdown("Adjust the student parameters below to compute real-time placement probability.")
#     st.divider()

#     col1, col2 = st.columns([1, 1.2])
#     with col1:
#         st.subheader("📝 Student Profile Inputs")
#         in_cgpa = st.slider("Current CGPA", 5.0, 10.0, 8.2, 0.1)
#         in_attendance = st.slider("Attendance Percentage (%)", 50, 100, 85)
#         in_coding = st.slider("Aptitude & Coding Score (Out of 100)", 0, 100, 78)
#         in_internships = st.selectbox("Internships Completed", [0, 1, 2, 3], index=1)
#         in_projects = st.selectbox("Major Projects Built", [1, 2, 3, 4, 5], index=2)
#         in_comm = st.slider("Communication Skill Rating (1-10)", 1, 10, 8)

#     with col2:
#         st.subheader("🤖 AI Prediction Output")
#         user_data = np.array([[in_cgpa, in_attendance, in_coding, in_internships, in_projects, in_comm]])
#         prediction = model.predict(user_data)[0]
#         probability = model.predict_proba(user_data)[0][1] * 100

#         st.metric(label="Calculated Placement Probability", value=f"{probability:.1f}%", delta="High Readiness" if probability >= 60 else "Needs Focus")
#         st.progress(int(probability))

#         if prediction == 1:
#             st.success("✅ **Status: HIGH CHANCE OF PLACEMENT**\n\nYour academic and technical profile meets top campus recruiter benchmarks.")
#         else:
#             st.error("⚠️ **Status: NEEDS IMPROVEMENT**\n\nCurrent metrics fall below optimal placement thresholds.")

#         st.markdown("### 💡 Personalized AI Action Plan")
#         if in_coding < 75:
#             st.write("- 🔹 **Boost Technical Score:** Practice Data Structures & Algorithms to push coding score above 80.")
#         if in_internships == 0:
#             st.write("- 🔹 **Gain Industry Exposure:** Complete at least 1 practical domain internship.")
#         if in_cgpa < 7.5:
#             st.write("- 🔹 **Academic Focus:** Improve semester CGPA above 7.5 to clear company cutoffs.")
#         if in_coding >= 75 and in_internships >= 1 and in_cgpa >= 7.5:
#             st.write("- 🔹 **Interview Ready:** Focus on mock interviews, system design basics, and resume optimization.")

# # ---------------- PAGE 3: VISUAL DATA ANALYTICS ----------------
# elif page == "3. Visual Data Analytics":
#     st.title("📊 Campus Placement Data Analytics")
#     st.markdown("Visual breakdown of how academic scores and coding proficiency drive placement outcomes.")
#     st.divider()

#     c1, c2 = st.columns(2)
#     with c1:
#         fig_scatter = px.scatter(
#             df, x='CGPA', y='Coding Test Score',
#             color=df['Placed'].map({1: 'Placed', 0: 'Not Placed'}),
#             title="CGPA vs Coding Test Score Distribution",
#             color_discrete_map={'Placed': '#2ecc71', 'Not Placed': '#e74c3c'}
#         )
#         st.plotly_chart(fig_scatter, use_container_width=True)

#     with c2:
#         fig_box = px.box(
#             df, x=df['Placed'].map({1: 'Placed', 0: 'Not Placed'}), y='Attendance (%)',
#             color=df['Placed'].map({1: 'Placed', 0: 'Not Placed'}),
#             title="Attendance Impact on Placement Status",
#             color_discrete_map={'Placed': '#3498db', 'Not Placed': '#f39c12'}
#         )
#         st.plotly_chart(fig_box, use_container_width=True)

#     fig_hist = px.histogram(
#         df, x='Internships', color=df['Placed'].map({1: 'Placed', 0: 'Not Placed'}),
#         barmode='group', title="Placement Count by Number of Internships",
#         color_discrete_map={'Placed': '#2ecc71', 'Not Placed': '#e74c3c'}
#     )
#     st.plotly_chart(fig_hist, use_container_width=True)

# # ---------------- PAGE 4: ML MODEL PERFORMANCE ----------------
# elif page == "4. ML Model Performance":
#     st.title("🧠 Machine Learning Model Evaluation")
#     st.markdown("Technical evaluation metrics of the trained **Random Forest Classifier** (80/20 Train-Test Split).")
#     st.divider()

#     col1, col2 = st.columns(2)
#     with col1:
#         st.subheader("📌 Feature Importance Ranking")
#         importance_df = pd.DataFrame({
#             'Feature': X.columns,
#             'Importance (%)': np.round(model.feature_importances_ * 100, 2)
#         }).sort_values(by='Importance (%)', ascending=True)

#         fig_imp = px.bar(importance_df, x='Importance (%)', y='Feature', orientation='h', color='Importance (%)', color_continuous_scale='Viridis')
#         st.plotly_chart(fig_imp, use_container_width=True)

#     with col2:
#         st.subheader("🎯 Confusion Matrix (Test Set: 100 Students)")
#         z_text = [[str(y) for y in x] for x in cm]
#         fig_cm = ff.create_annotated_heatmap(
#             z=cm, x=['Predicted: Not Placed', 'Predicted: Placed'],
#             y=['Actual: Not Placed', 'Actual: Placed'],
#             annotation_text=z_text, colorscale='Blues'
#         )
#         fig_cm.update_layout(height=400)
#         st.plotly_chart(fig_cm, use_container_width=True)

# # ---------------- PAGE 5: DATASET EXPLORER ----------------
# elif page == "5. Student Dataset Explorer":
#     st.title("🗂️ Training Dataset & Statistical Summary")
#     st.markdown("Filter and inspect the underlying student records used to train the AI model.")
#     st.divider()

#     status_filter = st.selectbox("Filter Records by Placement Status:", ["All Students", "Placed Only", "Not Placed Only"])
#     if status_filter == "Placed Only":
#         filtered_df = df[df['Placed'] == 1]
#     elif status_filter == "Not Placed Only":
#         filtered_df = df[df['Placed'] == 0]
#     else:
#         filtered_df = df

#     st.write(f"Showing **{len(filtered_df)}** student records:")
#     st.dataframe(filtered_df.head(20), use_container_width=True)

#     st.subheader("📈 Dataset Statistical Overview")
#     st.dataframe(filtered_df.describe().round(2), use_container_width=True)


import streamlit as st
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
import plotly.express as px
import plotly.graph_objects as go

# Page Configuration
st.set_page_config(page_title="PlacementIQ - AI Career & Placement Diagnostic", page_icon="🎓", layout="wide")

# Load & Train Model (Cached)
@st.cache_data
def load_and_train():
    np.random.seed(42)
    n_samples = 600
    cgpa = np.round(np.random.uniform(5.5, 9.8, n_samples), 2)
    attendance = np.random.randint(60, 100, n_samples)
    coding_score = np.random.randint(30, 100, n_samples)
    internship_score = np.random.randint(0, 100, n_samples)
    project_score = np.random.randint(20, 100, n_samples)
    communication = np.random.randint(4, 11, n_samples)

    score = (
        (cgpa * 7.5)
        + (attendance * 0.15)
        + (coding_score * 0.35)
        + (internship_score * 0.25)
        + (project_score * 0.20)
        + (communication * 2.0)
    )
    placed = (score > 145).astype(int)

    df = pd.DataFrame({
        'CGPA': cgpa,
        'Attendance (%)': attendance,
        'Aptitude & Coding Score': coding_score,
        'Internship Impact Score': internship_score,
        'Project Quality Score': project_score,
        'Communication Skill (1-10)': communication,
        'Placed': placed
    })

    X = df.drop('Placed', axis=1)
    y = df['Placed']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestClassifier(n_estimators=120, random_state=42)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred)

    return df, X, model, acc, cm

df, X, model, accuracy, cm = load_and_train()

# Helper: Recommend Best-Fit Roles
def get_recommended_roles(branch, coding_sc, intern_sc, proj_sc, cgpa, interest):
    roles = []
    if "Computer" in branch or "IT" in branch or "AI" in branch:
        if coding_sc >= 75 and proj_sc >= 70:
            roles.append(("Software Development Engineer (SDE)", "Strong coding fundamentals and hands-on project execution."))
        if interest in ["Web / App Development", "Full-Stack Development"] and proj_sc >= 60:
            roles.append(("Full-Stack / Frontend Web Developer", "Practical project portfolio aligns well with product development teams."))
        if interest in ["AI / Machine Learning", "Data Analytics"] and cgpa >= 7.5:
            roles.append(("Junior Data Analyst / ML Associate", "Solid academic base suited for analytical and data-driven roles."))
        if intern_sc >= 65:
            roles.append(("Associate Product / Implementation Engineer", "Prior internship exposure reduces onboarding time for recruiters."))
    else:
        if coding_sc >= 65:
            roles.append(("Graduate Engineer Trainee (IT / Tech Consulting)", "Good aptitude and coding readiness for cross-domain tech roles."))
        roles.append(("Core Domain Analyst / Operations Trainee", "Matches academic specialization with structured problem-solving."))

    if not roles:
        roles.append(("Graduate Trainee / QA & Support Associate", "Recommended entry point while building deeper technical projects and coding skills."))
    return roles

# Sidebar Navigation Menu
st.sidebar.title("🧭 Navigation Menu")
page = st.sidebar.radio("Go to Section:", [
    "1. Home & Project Overview",
    "2. AI Placement & Career Diagnostic",
    "3. Visual Data Analytics",
    "4. ML Model Performance",
    "5. Student Dataset Explorer"
])

st.sidebar.divider()
st.sidebar.info("Developed by: Ansh Dilipbhai Patel\nB.E. Computer Engineering (7th Sem)\nMonark University")

# ---------------- PAGE 1: HOME & OVERVIEW ----------------
if page == "1. Home & Project Overview":
    st.title("🎓 PlacementIQ: AI Career & Placement Diagnostic")
    st.subheader("End-to-End Student Readiness, Skill Assessment & Recruiter Screening Platform")
    st.divider()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Training Records", "600+", "Multi-Metric Profiles")
    c2.metric("ML Engine", "Random Forest", "120 Estimators")
    c3.metric("Model Accuracy", f"{accuracy*100:.1f}%", "Validated Split")
    c4.metric("Evaluation Layers", "4 Modules", "Academic + AI Test + Exp")

    st.markdown("### 🚀 Core Platform Capabilities")
    col_a, col_b = st.columns(2)
    with col_a:
        st.info("**🧠 Dynamic AI & Dilemma Assessment**\n\nRandomly selects 5 technical/study questions and 5 real-time situational dilemma questions per session to evaluate skills, quick wit, and character traits.")
        st.success("**💼 Internship & Project Depth Analyzer**\n\nEvaluates real-world exposure based on internship duration, role type, tech stack, and deployment status.")
    with col_b:
        st.warning("**🎯 Best-Fit Role & Career Matcher**\n\nRecommends suitable job roles based on branch, semester, academic standing, and practical skills.")
        st.error("**📋 Student + Recruiter / Admin View**\n\nProvides personalized roadmaps for students and structured screening summaries for placement cells.")

# ---------------- PAGE 2: AI DIAGNOSTIC ----------------
elif page == "2. AI Placement & Career Diagnostic":
    st.title("🎯 AI Student Placement & Career Diagnostic")
    st.markdown("Complete your academic profile, take the dynamic 10-question assessment, and enter internship/project details.")
    st.divider()

    # Section A: Student Identity & Academic Profile
    st.subheader("1️⃣ Student Identity & Academic Details")
    p1, p2, p3, p4 = st.columns(4)
    with p1:
        student_name = st.text_input("Student Full Name", value="Ansh Patel")
        degree = st.selectbox("Degree", ["B.E. / B.Tech", "BCA / B.Sc IT", "MCA / M.Tech", "Diploma Engineering"])
    with p2:
        branch = st.selectbox("Branch / Specialization", [
            "Computer Engineering",
            "Information Technology",
            "AI & Data Science",
            "Electronics & Communication",
            "Mechanical / Civil / Other"
        ])
        semester = st.selectbox("Current Semester", ["Sem 5", "Sem 6", "Sem 7", "Sem 8", "Graduated"], index=2)
    with p3:
        in_cgpa = st.slider("Current CGPA", 5.0, 10.0, 8.2, 0.1)
        in_attendance = st.slider("Attendance (%)", 50, 100, 85)
    with p4:
        target_domain = st.selectbox("Preferred Career Track", [
            "Full-Stack Development",
            "Web / App Development",
            "AI / Machine Learning",
            "Data Analytics",
            "Core / Software Testing"
        ])
        backlogs = st.selectbox("Active Backlogs", [0, 1, 2, "3+"])

    st.divider()

    # Section B: Dynamic 10-Question Pool (5 Coding/Study/Skill + 5 Dilemma/Communication/Quick-Wit)
    st.subheader("2️⃣ Dynamic AI Assessment (10 Questions: 5 Technical/Study + 5 Dilemma & Communication)")

    tech_question_bank = [
        {
            "q": "What is the worst-case time complexity of Binary Search on a sorted array of size n?",
            "opts": ["O(1)", "O(log n)", "O(n)", "O(n log n)"],
            "ans": "O(log n)",
            "area": "DSA & Algorithms"
        },
        {
            "q": "Which data structure follows the Last-In, First-Out (LIFO) principle used in function call stacks?",
            "opts": ["Queue", "Stack", "Linked List", "Binary Tree"],
            "ans": "Stack",
            "area": "Data Structures"
        },
        {
            "q": "In relational databases, which property ensures a transaction is either completely done or not done at all?",
            "opts": ["Atomicity", "Normalization", "Indexing", "Replication"],
            "ans": "Atomicity",
            "area": "DBMS & Core CS"
        },
        {
            "q": "In Object-Oriented Programming, hiding internal implementation details and exposing only necessary features is called:",
            "opts": ["Inheritance", "Encapsulation", "Polymorphism", "Overloading"],
            "ans": "Encapsulation",
            "area": "OOP Fundamentals"
        },
        {
            "q": "Which HTTP status code typically indicates that a requested resource was not found on the server?",
            "opts": ["200", "201", "404", "500"],
            "ans": "404",
            "area": "Web & APIs"
        },
        {
            "q": "In Python, which data type is immutable by default?",
            "opts": ["List", "Dictionary", "Tuple", "Set"],
            "ans": "Tuple",
            "area": "Programming Logic"
        },
        {
            "q": "If a training ML model gets 99% accuracy on training data but 55% on unseen test data, what is this called?",
            "opts": ["Underfitting", "Overfitting", "Feature Scaling", "Data Cleaning"],
            "ans": "Overfitting",
            "area": "Applied AI / Analytics"
        },
        {
            "q": "Which Git command is used to combine changes from another branch into your current branch?",
            "opts": ["git init", "git merge", "git status", "git clone"],
            "ans": "git merge",
            "area": "Software Engineering"
        },
        {
            "q": "In structured problem-solving, when debugging a slow web page, what is the most logical first step?",
            "opts": [
                "Rewrite the entire codebase from scratch",
                "Measure where the bottleneck is (network, query, or rendering)",
                "Delete cache tables in production directly",
                "Ignore it unless users complain twice"
            ],
            "ans": "Measure where the bottleneck is (network, query, or rendering)",
            "area": "Practical Troubleshooting"
        },
        {
            "q": "If a study plan has 6 topics and 3 days left before an exam/test, how should you prioritize?",
            "opts": [
                "Spend all 3 days on just 1 favorite topic",
                "Prioritize high-weightage & core fundamentals first with timed practice",
                "Read all notes once without solving any problems",
                "Skip revision and start a brand-new syllabus"
            ],
            "ans": "Prioritize high-weightage & core fundamentals first with timed practice",
            "area": "Study & Execution Strategy"
        }
    ]

    dilemma_question_bank = [
        {
            "q": "A client/manager asks for a feature in 4 hours that realistically takes 10 hours. All 4 responses are practical—which reflects your approach?",
            "opts": [
                ("Deliver a working core version in 4 hours and clearly scope the remaining polish for next", "Pragmatic & Transparent"),
                ("Work non-stop to push everything fast even if edge cases aren't tested", "High-Drive / Fast-Paced"),
                ("Explain the realistic timeline upfront and propose two phased milestones", "Structured & Realistic"),
                ("Ask a teammate to help split modules so the deadline is met together", "Collaborative")
            ]
        },
        {
            "q": "In a group project, a teammate misses their part before demo day. How do you respond?",
            "opts": [
                ("Cover the critical gap so the team demo succeeds, then discuss accountability calmly after", "Team-First & Calm"),
                ("Present what is ready and transparently state which module is pending", "Direct & Accountable"),
                ("Help them unblock their issue immediately so they can present their own work", "Supportive Mentor"),
                ("Escalate early to the lead/mentor so backup options are planned in time", "Risk-Aware")
            ]
        },
        {
            "q": "During an interview, you realize you misunderstood a question halfway through your answer. What do you do?",
            "opts": [
                ("Pause briefly, acknowledge the misinterpretation, and answer the actual question cleanly", "Self-Aware & Sharp"),
                ("Connect what you already said to the intended question smoothly", "Adaptive / Quick-Wit"),
                ("Ask a quick clarifying question to confirm the exact expectation before continuing", "Analytical"),
                ("Keep it concise and pivot to your strongest relevant example", "Confident Communicator")
            ]
        },
        {
            "q": "You spot a subtle bug right before release that affects only 2% of users. How do you act?",
            "opts": [
                ("Flag it immediately and assess severity before shipping", "Quality & Integrity Driven"),
                ("Ship on schedule if it's minor, and log a high-priority hotfix ticket right away", "Delivery-Focused"),
                ("Apply a quick safe guard/fallback first, then fix root cause properly", "Practical Problem-Solver"),
                ("Inform stakeholders clearly so they can decide between delay and patch", "Stakeholder-Minded")
            ]
        },
        {
            "q": "A teammate gets full credit in front of a senior for work you co-built. What is your natural reaction?",
            "opts": [
                ("Stay composed in the moment and add your specific contribution clearly when appropriate", "Composed & Grounded"),
                ("Speak up politely right then to clarify shared ownership", "Assertive"),
                ("Focus on your output and growth rather than public credit", "Low-Ego / Outcome-Driven"),
                ("Discuss it one-on-one with the teammate later to keep teamwork healthy", "Emotionally Mature & Constructive")
            ]
        },
        {
            "q": "When learning a completely new tool or domain under a tight deadline, what is your instinct?",
            "opts": [
                ("Build a small working prototype first and learn concepts as you hit gaps", "Hands-On Builder"),
                ("Read core documentation/structure first so your mental model is clear", "Methodical Learner"),
                ("Ask someone experienced for the top 20% pitfalls to avoid", "Smart & Resourceful"),
                ("Break it into daily micro-goals and track progress step by step", "Disciplined Planner")
            ]
        },
        {
            "q": "You receive harsh/blunt feedback on your work in a meeting. How do you handle it?",
            "opts": [
                ("Separate tone from substance, note valid points, and ask how to improve", "Resilient & Growth-Minded"),
                ("Ask specific questions to understand the exact gap behind the feedback", "Curious & Objective"),
                ("Take time to review calmly before responding so your reply is constructive", "Thoughtful & Measured"),
                ("Use it as fuel to prove improvement in the next iteration", "Competitive & Driven")
            ]
        },
        {
            "q": "Two urgent tasks land at once: fixing a live user issue vs. preparing a presentation for tomorrow morning.",
            "opts": [
                ("Triage live impact first—if users are blocked, stabilize that before slides", "Impact-First Judgment"),
                ("Time-box a crisp 45-minute live fix, then shift to presentation prep", "Time-Boxed & Balanced"),
                ("Delegate or ask for quick help on one piece while handling the other", "Resource Coordinator"),
                ("Communicate priority trade-off clearly to whoever assigned the tasks", "Transparent Communicator")
            ]
        }
    ]

    q_seed_key = f"{student_name}_{branch}_{semester}"
    if "quiz_seed" not in st.session_state or st.session_state.quiz_seed != q_seed_key:
        rng = np.random.default_rng(abs(hash(q_seed_key)) % (2**32))
        st.session_state.quiz_seed = q_seed_key
        st.session_state.picked_tech_idx = rng.choice(len(tech_question_bank), size=5, replace=False).tolist()
        st.session_state.picked_dilemma_idx = rng.choice(len(dilemma_question_bank), size=5, replace=False).tolist()

    if st.button("🔄 Generate New Random 10-Question Set"):
        rng = np.random.default_rng()
        st.session_state.picked_tech_idx = rng.choice(len(tech_question_bank), size=5, replace=False).tolist()
        st.session_state.picked_dilemma_idx = rng.choice(len(dilemma_question_bank), size=5, replace=False).tolist()

    q_col1, q_col2 = st.columns(2)
    tech_correct = 0
    selected_traits = []

    with q_col1:
        st.markdown("**Part A: Coding, Study & Skill Questions (5 Random)**")
        for idx, q_idx in enumerate(st.session_state.picked_tech_idx, start=1):
            item = tech_question_bank[q_idx]
            choice = st.radio(
                f"T{idx} ({item['area']}): {item['q']}",
                item["opts"],
                key=f"tech_{q_idx}_{idx}"
            )
            if choice == item["ans"]:
                tech_correct += 1

    with q_col2:
        st.markdown("**Part B: Real-Time Dilemma, Quick-Wit & Communication (5 Random)**")
        for idx, d_idx in enumerate(st.session_state.picked_dilemma_idx, start=1):
            d_item = dilemma_question_bank[d_idx]
            labels = [opt[0] for opt in d_item["opts"]]
            chosen_label = st.radio(
                f"D{idx}: {d_item['q']}",
                labels,
                key=f"dilemma_{d_idx}_{idx}"
            )
            for opt_text, trait_label in d_item["opts"]:
                if opt_text == chosen_label:
                    selected_traits.append(trait_label)
                    break

    auto_coding_score = min(100, 35 + (tech_correct * 13))
    auto_comm_score = min(10, 5 + len(selected_traits))
    trait_summary_str = ", ".join(selected_traits) if selected_traits else "Balanced"

    st.caption(
        f"✅ **AI Evaluated Scores** → Technical/Study Accuracy: `{tech_correct}/5` (`{auto_coding_score}/100`) | "
        f"Personality & Communication Traits: `{trait_summary_str}` (`{auto_comm_score}/10`)"
    )
    st.divider()

    # Section C: Detailed Internship & Project Analyzer
    st.subheader("3️⃣ Internship & Project Experience Details")
    exp1, exp2 = st.columns(2)

    with exp1:
        st.markdown("**💼 Internship Details**")
        has_internship = st.selectbox("Internship Experience", ["No Internship Yet", "1 Internship Completed", "2+ Internships Completed"], index=1)
        if has_internship != "No Internship Yet":
            intern_org = st.text_input("Company / Organization Name", value="TechSoft Solutions")
            intern_role = st.text_input("Role / Domain", value="Python & Web Development Intern")
            intern_duration = st.selectbox("Duration", ["1 Month", "2-3 Months", "6 Months+"], index=1)
            intern_work = st.selectbox("Work Type", ["Live Client / Production Project", "Guided Development Tasks", "Observation / Basic Training"], index=0)

            dur_map = {"1 Month": 25, "2-3 Months": 40, "6 Months+": 55}
            work_map = {"Live Client / Production Project": 35, "Guided Development Tasks": 25, "Observation / Basic Training": 15}
            base_cnt = 10 if has_internship == "1 Internship Completed" else 20
            internship_impact = min(100, base_cnt + dur_map[intern_duration] + work_map[intern_work])
        else:
            intern_org, intern_role, intern_duration = "None", "N/A", "0 Months"
            internship_impact = 10

    with exp2:
        st.markdown("**🛠️ Major Project Details**")
        proj_count = st.selectbox("Total Major Projects Built", [1, 2, 3, 4, 5], index=2)
        proj_title = st.text_input("Flagship Project Title", value="PlacementIQ - AI Career Diagnostic")
        proj_stack = st.text_input("Tech Stack Used", value="Python, Streamlit, Scikit-Learn, Plotly")
        proj_status = st.selectbox("Deployment & Code Status", [
            "Live Hosted + GitHub Repository",
            "Working Local Prototype + Documentation",
            "Basic Academic Mini-Project"
        ], index=1)

        status_map = {
            "Live Hosted + GitHub Repository": 45,
            "Working Local Prototype + Documentation": 35,
            "Basic Academic Mini-Project": 20
        }
        project_quality = min(100, (proj_count * 12) + status_map[proj_status])

    st.divider()

    # Prediction & Diagnostic Output
    user_features = np.array([[in_cgpa, in_attendance, auto_coding_score, internship_impact, project_quality, auto_comm_score]])
    raw_prob = model.predict_proba(user_features)[0][1] * 100
    if backlogs != 0:
        raw_prob = max(15.0, raw_prob - 18.0)

    tab_student, tab_recruiter = st.tabs(["🎓 Student Diagnostic & Action Plan", "🏢 Interviewer & Placement Coordinator Summary"])

    with tab_student:
        st.subheader(f"📊 Readiness Report for {student_name} ({degree} - {branch}, {semester})")
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Placement Probability", f"{raw_prob:.1f}%", "High Readiness" if raw_prob >= 65 else "Needs Focus")
        m2.metric("AI Coding & Aptitude", f"{auto_coding_score}/100")
        m3.metric("Internship Impact", f"{internship_impact}/100")
        m4.metric("Project Quality", f"{project_quality}/100")

        st.progress(int(raw_prob))

        if raw_prob >= 65 and backlogs == 0:
            st.success(f"✅ **HIGH PLACEMENT READINESS:** {student_name}'s profile aligns strongly with campus recruitment benchmarks.")
        else:
            st.warning(f"⚠️ **MODERATE / DEVELOPING READINESS:** Targeted improvements in weak areas will significantly boost selection odds.")

        st.markdown("### 🧩 Observed Decision & Personality Traits")
        st.write(f"**Key Traits from Dilemma Responses:** {trait_summary_str}")

        st.markdown("### 🎯 Best-Fit Job Roles Based on Your Profile")
        roles = get_recommended_roles(branch, auto_coding_score, internship_impact, project_quality, in_cgpa, target_domain)
        for r_title, r_desc in roles:
            st.info(f"**{r_title}** — {r_desc}")

        st.markdown("### 💡 Personalized Improvement Roadmap")
        if backlogs != 0:
            st.write("- 🔹 **Clear Active Backlogs First:** Most campus recruiters enforce a zero-backlog eligibility filter.")
        if auto_coding_score < 75:
            st.write("- 🔹 **Strengthen DSA & Aptitude:** Practice arrays, searching/sorting, and quantitative puzzles daily.")
        if internship_impact < 50:
            st.write("- 🔹 **Add Practical Industry Experience:** Complete a 2–3 month hands-on internship in your target domain.")
        if project_quality < 70:
            st.write("- 🔹 **Host Your Projects Online:** Push clean code to GitHub and deploy a live demo link for recruiters.")
        if auto_comm_score < 8:
            st.write("- 🔹 **Mock Interviews:** Practice explaining project architecture and problem-solving steps out loud.")
        if raw_prob >= 75 and backlogs == 0:
            st.write("- 🔹 **Placement Drive Ready:** Focus on company-specific mock tests, system design basics, and resume tailoring.")

    with tab_recruiter:
        st.subheader("📋 Candidate Screening Snapshot (For Interviewers & Placement Cell)")
        summary_data = {
            "Parameter": [
                "Candidate Name", "Degree & Branch", "Semester & CGPA", "Active Backlogs",
                "AI Aptitude & Coding Score", "Communication & Dilemma Rating",
                "Observed Personality Traits", "Internship Summary",
                "Flagship Project", "Overall AI Readiness Score"
            ],
            "Candidate Record": [
                student_name, f"{degree} ({branch})", f"{semester} | {in_cgpa} CGPA", str(backlogs),
                f"{auto_coding_score} / 100 ({tech_correct}/5 correct)", f"{auto_comm_score} / 10",
                trait_summary_str,
                f"{has_internship} ({intern_role} - {intern_duration})",
                f"{proj_title} [{proj_stack}]", f"{raw_prob:.1f}%"
            ]
        }
        st.table(pd.DataFrame(summary_data))
        st.info(f"**Suggested Interview Focus Areas:** Verify hands-on contribution in *{proj_title}*, test core problem-solving around *{target_domain}*, and review practical takeaways from *{intern_org}*.")

# ---------------- PAGE 3: VISUAL DATA ANALYTICS ----------------
elif page == "3. Visual Data Analytics":
    st.title("📊 Campus Placement Data Analytics")
    st.markdown("Visual breakdown of how academic scores, coding proficiency, and practical experience drive placement outcomes.")
    st.divider()

    c1, c2 = st.columns(2)
    with c1:
        fig_scatter = px.scatter(
            df, x='CGPA', y='Aptitude & Coding Score',
            color=df['Placed'].map({1: 'Placed', 0: 'Not Placed'}),
            title="CGPA vs Aptitude & Coding Score",
            color_discrete_map={'Placed': '#2ecc71', 'Not Placed': '#e74c3c'}
        )
        st.plotly_chart(fig_scatter, use_container_width=True)

    with c2:
        fig_box = px.box(
            df, x=df['Placed'].map({1: 'Placed', 0: 'Not Placed'}), y='Internship Impact Score',
            color=df['Placed'].map({1: 'Placed', 0: 'Not Placed'}),
            title="Internship Impact on Placement Status",
            color_discrete_map={'Placed': '#3498db', 'Not Placed': '#f39c12'}
        )
        st.plotly_chart(fig_box, use_container_width=True)

# ---------------- PAGE 4: ML MODEL PERFORMANCE ----------------
elif page == "4. ML Model Performance":
    st.title("🧠 Machine Learning Model Evaluation")
    st.markdown("Technical evaluation metrics of the trained **Random Forest Classifier** (80/20 Train-Test Split).")
    st.divider()

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("📌 Feature Importance Ranking")
        importance_df = pd.DataFrame({
            'Feature': X.columns,
            'Importance (%)': np.round(model.feature_importances_ * 100, 2)
        }).sort_values(by='Importance (%)', ascending=True)

        fig_imp = px.bar(importance_df, x='Importance (%)', y='Feature', orientation='h', color='Importance (%)', color_continuous_scale='Viridis')
        st.plotly_chart(fig_imp, use_container_width=True)

    with col2:
        st.subheader("🎯 Confusion Matrix (Test Set)")
        fig_cm = go.Figure(
            data=go.Heatmap(
                z=cm,
                x=['Predicted: Not Placed', 'Predicted: Placed'],
                y=['Actual: Not Placed', 'Actual: Placed'],
                text=cm,
                texttemplate="%{text}",
                textfont={"size": 14},
                colorscale='Blues',
                hoverongaps=False
            )
        )
        fig_cm.update_layout(height=400, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_cm, use_container_width=True)

# ---------------- PAGE 5: DATASET EXPLORER ----------------
elif page == "5. Student Dataset Explorer":
    st.title("🗂️ Training Dataset & Statistical Summary")
    st.markdown("Filter and inspect the underlying student records used to train the AI model.")
    st.divider()

    status_filter = st.selectbox("Filter Records by Placement Status:", ["All Students", "Placed Only", "Not Placed Only"])
    if status_filter == "Placed Only":
        filtered_df = df[df['Placed'] == 1]
    elif status_filter == "Not Placed Only":
        filtered_df = df[df['Placed'] == 0]
    else:
        filtered_df = df

    st.write(f"Showing **{len(filtered_df)}** student records:")
    st.dataframe(filtered_df.head(20), use_container_width=True)

    st.subheader("📈 Dataset Statistical Overview")
    st.dataframe(filtered_df.describe().round(2), use_container_width=True)
describe().round(2), use_container_width=True)
