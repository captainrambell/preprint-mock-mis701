import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from data import get_topics, get_students, get_items, get_exam_history

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="BacMock — Bac II Mock Exam Platform",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  /* Global */
  [data-testid="stAppViewContainer"] { background: #f4f6fa; }
  [data-testid="stSidebar"] { background: #ffffff; border-right: 1px solid #e2e8f0; }
  [data-testid="stSidebar"] h1 { color: #2563eb; font-size: 1.4rem; margin-bottom: 0; }

  /* Metric cards */
  [data-testid="metric-container"] {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 16px 20px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.07);
  }
  [data-testid="stMetricValue"] { font-size: 2rem !important; font-weight: 700; }

  /* Headers */
  h1, h2, h3 { color: #0f172a; }
  .page-subtitle { color: #94a3b8; font-size: 0.9rem; margin-top: -10px; margin-bottom: 20px; }

  /* Alert boxes */
  .alert-info  { background:#eff6ff; border:1px solid #bfdbfe; color:#1e40af; padding:12px 16px; border-radius:8px; margin-bottom:16px; font-size:0.88rem; }
  .alert-warn  { background:#fffbeb; border:1px solid #fde68a; color:#92400e; padding:12px 16px; border-radius:8px; margin-bottom:16px; font-size:0.88rem; }
  .alert-green { background:#f0fdf4; border:1px solid #bbf7d0; color:#065f46; padding:12px 16px; border-radius:8px; margin-bottom:16px; font-size:0.88rem; }

  /* Chips */
  .chip-red    { background:#fef2f2; color:#b91c1c; border:1px solid #fecaca; padding:4px 10px; border-radius:20px; font-size:0.8rem; display:inline-block; margin:3px; }
  .chip-yellow { background:#fffbeb; color:#92400e; border:1px solid #fde68a; padding:4px 10px; border-radius:20px; font-size:0.8rem; display:inline-block; margin:3px; }
  .chip-green  { background:#f0fdf4; color:#065f46; border:1px solid #bbf7d0; padding:4px 10px; border-radius:20px; font-size:0.8rem; display:inline-block; margin:3px; }

  /* Remediation cards */
  .rem-card-red    { border-left:4px solid #dc2626; background:#fff; border-radius:8px; padding:14px 16px; margin-bottom:12px; box-shadow:0 1px 3px rgba(0,0,0,0.06); }
  .rem-card-yellow { border-left:4px solid #d97706; background:#fff; border-radius:8px; padding:14px 16px; margin-bottom:12px; box-shadow:0 1px 3px rgba(0,0,0,0.06); }

  /* Divider */
  hr { border: none; border-top: 1px solid #e2e8f0; margin: 20px 0; }

  /* Hide Streamlit branding */
  #MainMenu, footer { visibility: hidden; }
  header[data-testid="stHeader"] { background: rgba(244,246,250,0.95); }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("# 📝 BacMock")
    st.caption("Bac II Mock Exam Platform")
    st.markdown("---")

    page = st.radio(
        "Navigate",
        ["🏠 Dashboard", "📤 Upload Exam", "📋 Exam History", "📊 Class Reports", "🔲 Student Matrix"],
        label_visibility="collapsed",
    )

    st.markdown("---")
    st.markdown(
        "<div style='font-size:11px;color:#94a3b8;'>🟢 Demo Mode<br/>Provincial School, Cambodia</div>",
        unsafe_allow_html=True,
    )

# ── Load data ─────────────────────────────────────────────────────────────────
topics_df   = get_topics()
students_df = get_students()
items_df    = get_items()
history_df  = get_exam_history()

# ── Helper: color by pct ──────────────────────────────────────────────────────
def color_pct(p):
    if p < 50:   return "#dc2626"
    elif p < 60: return "#d97706"
    else:        return "#059669"

def badge_class(p):
    if p < 50:   return "chip-red"
    elif p < 60: return "chip-yellow"
    else:        return "chip-green"

# ══════════════════════════════════════════════════════════════════════════════
# PAGE 1 — DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════
if page == "🏠 Dashboard":
    st.title("Class Summary Dashboard")
    st.markdown('<p class="page-subtitle">Mock Exam #3 — June 2025 · Grade 12 · Phnom Penh Provincial School</p>', unsafe_allow_html=True)

    st.markdown('<div class="alert-info">ℹ️ Exam #3 processed. 32 student scripts scored. <strong>5 topics below the 60% remediation threshold.</strong></div>', unsafe_allow_html=True)

    # ── Stat cards ──
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("📈 Class Average",    "63.4%", "+4.2% from Exam #2")
    c2.metric("✅ Students Passed",  "21",    "of 32 (65.6%)")
    c3.metric("⚠️ Weak Topics",      "5",     "below 60% threshold")
    c4.metric("🔴 At-Risk Students", "8",     "scored below 50%")

    st.markdown("---")

    col_left, col_right = st.columns(2)

    # ── Score distribution ──
    with col_left:
        st.subheader("Score Distribution")
        dist_df = pd.DataFrame({
            "Band":  ["0–40", "41–50", "51–60", "61–70", "71–80", "81–100"],
            "Count": [3, 5, 8, 7, 6, 3],
            "Color": ["#fca5a5","#fdba74","#fde68a","#93c5fd","#6ee7b7","#34d399"],
        })
        fig_dist = px.bar(
            dist_df, x="Band", y="Count",
            color="Band",
            color_discrete_sequence=dist_df["Color"].tolist(),
            text="Count",
        )
        fig_dist.update_traces(textposition="outside", marker_line_width=0.5, marker_line_color="rgba(0,0,0,0.1)")
        fig_dist.update_layout(
            showlegend=False, plot_bgcolor="#fff", paper_bgcolor="#fff",
            margin=dict(t=10,b=10,l=10,r=10), height=260,
            xaxis=dict(title="", showgrid=False),
            yaxis=dict(title="Students", showgrid=True, gridcolor="#f1f5f9"),
        )
        st.plotly_chart(fig_dist, use_container_width=True)

    # ── Priority recommendations ──
    with col_right:
        st.subheader("Priority Recommendations")
        st.markdown("Topics needing immediate remediation:")
        chips_html = ""
        for _, row in topics_df.iterrows():
            cls = badge_class(row["pct"])
            chips_html += f'<span class="{cls}">{"🔴" if row["pct"]<50 else "🟡" if row["pct"]<60 else "🟢"} {row["topic"]} ({row["pct"]}%)</span>'
        st.markdown(chips_html, unsafe_allow_html=True)
        st.markdown("<br><small style='color:#94a3b8'>🔴 Critical (&lt;50%) &nbsp;🟡 Review (50–60%) &nbsp;🟢 OK (&gt;60%)</small>", unsafe_allow_html=True)

    st.markdown("---")

    # ── Topic accuracy bar chart ──
    st.subheader("Topic Accuracy Rates")
    st.caption("Orange dashed line = 60% remediation threshold")

    fig_topics = go.Figure()
    fig_topics.add_trace(go.Bar(
        x=topics_df["pct"],
        y=topics_df["topic"],
        orientation="h",
        marker_color=[color_pct(p) for p in topics_df["pct"]],
        text=[f"{p}%" for p in topics_df["pct"]],
        textposition="outside",
        marker_line_width=0,
    ))
    fig_topics.add_vline(x=60, line_dash="dash", line_color="#f59e0b", line_width=2,
                         annotation_text="60% threshold", annotation_position="top right",
                         annotation_font_color="#f59e0b")
    fig_topics.update_layout(
        plot_bgcolor="#fff", paper_bgcolor="#fff",
        margin=dict(t=10,b=10,l=10,r=60), height=320,
        xaxis=dict(title="% Correct", range=[0,100], showgrid=True, gridcolor="#f1f5f9"),
        yaxis=dict(title="", autorange="reversed"),
        showlegend=False,
    )
    st.plotly_chart(fig_topics, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 2 — UPLOAD EXAM
# ══════════════════════════════════════════════════════════════════════════════
elif page == "📤 Upload Exam":
    st.title("Upload Exam Results")
    st.markdown('<p class="page-subtitle">Process a new mock exam batch from paper scripts</p>', unsafe_allow_html=True)

    # Progress steps
    steps_html = """
    <div style="display:flex;align-items:center;gap:0;margin-bottom:24px;flex-wrap:wrap;gap:4px">
      <div style="display:flex;align-items:center;gap:6px">
        <div style="width:26px;height:26px;border-radius:50%;background:#059669;color:white;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:700">✓</div>
        <span style="font-size:12px;font-weight:600;color:#0f172a">Exam Setup</span>
      </div>
      <div style="width:30px;height:1px;background:#cbd5e1;margin:0 6px"></div>
      <div style="display:flex;align-items:center;gap:6px">
        <div style="width:26px;height:26px;border-radius:50%;background:#2563eb;color:white;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:700">2</div>
        <span style="font-size:12px;font-weight:700;color:#0f172a">Upload Answers</span>
      </div>
      <div style="width:30px;height:1px;background:#cbd5e1;margin:0 6px"></div>
      <div style="display:flex;align-items:center;gap:6px">
        <div style="width:26px;height:26px;border-radius:50%;background:#f1f5f9;border:1px solid #cbd5e1;color:#94a3b8;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:700">3</div>
        <span style="font-size:12px;color:#94a3b8">Grader Review</span>
      </div>
      <div style="width:30px;height:1px;background:#cbd5e1;margin:0 6px"></div>
      <div style="display:flex;align-items:center;gap:6px">
        <div style="width:26px;height:26px;border-radius:50%;background:#f1f5f9;border:1px solid #cbd5e1;color:#94a3b8;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:700">4</div>
        <span style="font-size:12px;color:#94a3b8">Generate Report</span>
      </div>
    </div>
    """
    st.markdown(steps_html, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Exam Information")
        exam_title   = st.text_input("Exam Title", value="Mock Exam #4 — August 2025")
        subject      = st.selectbox("Subject", ["Mathematics", "Physics", "Chemistry", "Khmer Literature"])
        num_students = st.number_input("Number of Students", min_value=1, value=32)
        exam_date    = st.date_input("Exam Date")

        st.subheader("Answer Key Mapping")
        topic_names = ["Algebra","Trigonometry","Calculus","Probability","Geometry","Functions"]
        key_data = []
        for i in range(1, 11):
            c_item, c_ans, c_topic = st.columns([1, 1, 3])
            c_item.markdown(f"**Q{i}**")
            ans   = c_ans.selectbox("", ["A","B","C","D"], key=f"ans_{i}", label_visibility="collapsed")
            topic = c_topic.selectbox("", topic_names, key=f"topic_{i}", label_visibility="collapsed")
            key_data.append({"item": i, "answer": ans, "topic": topic})

    with col2:
        st.subheader("Upload Answer Sheets")
        uploaded = st.file_uploader(
            "Upload student answer sheet images (JPG, PNG)",
            type=["jpg","jpeg","png"],
            accept_multiple_files=True,
            help="Mobile camera photos are supported"
        )
        if uploaded:
            st.markdown(f'<div class="alert-green">✓ {len(uploaded)} answer sheet(s) uploaded and queued for processing</div>', unsafe_allow_html=True)

        st.markdown("---")

        if st.button("⚡ Process Exam", type="primary", use_container_width=True):
            with st.status("Processing exam...", expanded=True) as status:
                import time
                st.write("📷 Reading uploaded answer sheets...")
                time.sleep(0.6)
                st.write("🔢 Scoring student scripts...")
                time.sleep(0.6)
                st.write("📊 Computing item-level accuracy...")
                time.sleep(0.6)
                st.write("🗂️ Mapping items to Bac II topics...")
                time.sleep(0.6)
                st.write("📈 Generating topic performance reports...")
                time.sleep(0.6)
                status.update(label="✅ Report ready!", state="complete")
            st.success("Exam processed! Navigate to **Class Reports** to view results.")

        st.button("💾 Save Draft", use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 3 — EXAM HISTORY
# ══════════════════════════════════════════════════════════════════════════════
elif page == "📋 Exam History":
    st.title("Exam History")
    st.markdown('<p class="page-subtitle">All processed mock exams for this class</p>', unsafe_allow_html=True)

    st.dataframe(
        history_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Exam":         st.column_config.TextColumn("Exam", width="medium"),
            "Date":         st.column_config.TextColumn("Date"),
            "Students":     st.column_config.NumberColumn("Students"),
            "Avg Score (%)":st.column_config.ProgressColumn("Avg Score (%)", min_value=0, max_value=100, format="%.1f%%"),
            "Weak Topics":  st.column_config.NumberColumn("Weak Topics"),
            "Status":       st.column_config.TextColumn("Status"),
        }
    )

    st.markdown("---")
    st.subheader("Class Progress Over Exams")

    progress_df = pd.DataFrame({
        "Exam":  ["Exam #1\nFeb 2025", "Exam #2\nApr 2025", "Exam #3\nJun 2025"],
        "Score": [51.8, 59.2, 63.4],
        "Color": ["#fca5a5", "#fde68a", "#93c5fd"],
    })

    fig_prog = px.bar(
        progress_df, x="Exam", y="Score",
        color="Exam",
        color_discrete_sequence=progress_df["Color"].tolist(),
        text=[f"{s}%" for s in progress_df["Score"]],
    )
    fig_prog.add_hline(y=60, line_dash="dash", line_color="#d97706",
                       annotation_text="60% pass mark", annotation_font_color="#d97706")
    fig_prog.update_traces(textposition="outside", marker_line_width=0.5, marker_line_color="rgba(0,0,0,0.1)")
    fig_prog.update_layout(
        showlegend=False, plot_bgcolor="#fff", paper_bgcolor="#fff",
        margin=dict(t=20,b=10,l=10,r=10), height=300,
        xaxis=dict(title=""), yaxis=dict(title="Average Score (%)", range=[0,80], showgrid=True, gridcolor="#f1f5f9"),
    )
    st.plotly_chart(fig_prog, use_container_width=True)
    st.markdown('<div class="alert-green">↑ Consistent improvement across all 3 exams (+11.6 pts total)</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 4 — CLASS REPORTS
# ══════════════════════════════════════════════════════════════════════════════
elif page == "📊 Class Reports":
    st.title("Detailed Analytic Report")
    st.markdown('<p class="page-subtitle">Mock Exam #3 · Mathematics · June 10, 2025 · 32 students</p>', unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["📈 Overview", "🔍 Item Analysis", "🎯 Remediation Plan"])

    # ── Tab 1: Overview ──
    with tab1:
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Topic Performance Summary")
            fig_t = go.Figure(go.Bar(
                x=topics_df["pct"], y=topics_df["topic"], orientation="h",
                marker_color=[color_pct(p) for p in topics_df["pct"]],
                text=[f"{p}%" for p in topics_df["pct"]], textposition="outside",
                marker_line_width=0,
            ))
            fig_t.add_vline(x=60, line_dash="dash", line_color="#f59e0b", line_width=2)
            fig_t.update_layout(
                plot_bgcolor="#fff", paper_bgcolor="#fff",
                margin=dict(t=10,b=10,l=10,r=50), height=300,
                xaxis=dict(range=[0,100], showgrid=True, gridcolor="#f1f5f9", title="% Correct"),
                yaxis=dict(autorange="reversed", title=""),
                showlegend=False,
            )
            st.plotly_chart(fig_t, use_container_width=True)

        with col2:
            st.subheader("Performance Breakdown")
            breakdown = pd.DataFrame({
                "Band":     ["Excellent (80–100%)", "Good (70–79%)", "Average (60–69%)", "Below Avg (50–59%)", "At Risk (<50%)"],
                "Students": [6, 9, 6, 3, 8],
                "Color":    ["#059669","#2563eb","#0891b2","#d97706","#dc2626"],
            })
            fig_b = px.bar(
                breakdown, x="Students", y="Band", orientation="h",
                color="Band", color_discrete_sequence=breakdown["Color"].tolist(),
                text="Students",
            )
            fig_b.update_traces(textposition="outside", marker_line_width=0)
            fig_b.update_layout(
                showlegend=False, plot_bgcolor="#fff", paper_bgcolor="#fff",
                margin=dict(t=10,b=10,l=10,r=40), height=300,
                xaxis=dict(title="Number of Students", showgrid=True, gridcolor="#f1f5f9"),
                yaxis=dict(title="", autorange="reversed"),
            )
            st.plotly_chart(fig_b, use_container_width=True)

    # ── Tab 2: Item Analysis ──
    with tab2:
        st.subheader("Item-Level Analysis (20 items)")

        def difficulty(p):
            return "Hard" if p < 50 else "Medium" if p < 65 else "Easy"

        items_display = items_df.copy()
        items_display["Difficulty"] = items_display["pct"].apply(difficulty)
        items_display.columns = ["#","Topic","Correct Answer","% Correct","Difficulty"]

        st.dataframe(
            items_display,
            use_container_width=True,
            hide_index=True,
            column_config={
                "#":              st.column_config.NumberColumn("#", width="small"),
                "Topic":          st.column_config.TextColumn("Topic"),
                "Correct Answer": st.column_config.TextColumn("Answer", width="small"),
                "% Correct":      st.column_config.ProgressColumn("% Correct", min_value=0, max_value=100, format="%d%%"),
                "Difficulty":     st.column_config.TextColumn("Difficulty"),
            }
        )

    # ── Tab 3: Remediation Plan ──
    with tab3:
        st.markdown('<div class="alert-warn">⚠️ 5 topics require immediate remediation before the next mock exam. Plan at least 2 remedial sessions.</div>', unsafe_allow_html=True)

        weak_topics = topics_df[topics_df["pct"] < 60].copy()
        for _, row in weak_topics.iterrows():
            p = row["pct"]
            card_class = "rem-card-red" if p < 50 else "rem-card-yellow"
            icon  = "🔴 <strong>Critical.</strong> Majority of students failed this topic. Dedicate a full remedial session before Exam #4." if p < 50 \
                    else "🟡 <strong>Needs review.</strong> Around half of students are struggling. Include targeted practice in the next class."
            st.markdown(f"""
            <div class="{card_class}">
              <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px">
                <strong style="font-size:15px">{row['topic']}</strong>
                <strong style="color:{color_pct(p)};font-size:16px">{p}%</strong>
              </div>
              <div style="font-size:13px;color:#334155;line-height:1.6">{icon}</div>
            </div>
            """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 5 — STUDENT MATRIX
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🔲 Student Matrix":
    st.title("Student × Topic Matrix")
    st.markdown('<p class="page-subtitle">Per-student topic performance — Mock Exam #3</p>', unsafe_allow_html=True)

    st.markdown('<div class="alert-info">💡 Green = above 70% · Yellow = 50–70% · Red = below 50%</div>', unsafe_allow_html=True)

    # Build matrix dataframe
    matrix_data = {"Student": students_df["name"].tolist()}
    for i, topic in enumerate(topics_df["topic"].tolist()):
        matrix_data[topic] = [students_df.iloc[j]["scores"][i] for j in range(len(students_df))]

    matrix_df = pd.DataFrame(matrix_data)
    score_cols = topics_df["topic"].tolist()
    matrix_df["Average"] = matrix_df[score_cols].mean(axis=1).round(1)

    # Color styling
    def color_cell(val):
        if isinstance(val, (int, float)):
            if val < 50:   return "background-color:#fee2e2; color:#991b1b; font-weight:600"
            elif val < 70: return "background-color:#fef3c7; color:#92400e; font-weight:600"
            else:          return "background-color:#d1fae5; color:#065f46; font-weight:600"
        return ""

    styled = matrix_df.style.applymap(color_cell, subset=score_cols + ["Average"])

    st.dataframe(styled, use_container_width=True, hide_index=True, height=280)

    st.markdown("---")
    st.subheader("At-Risk Students")
    at_risk = matrix_df[matrix_df["Average"] < 50][["Student","Average"]]
    if len(at_risk):
        for _, row in at_risk.iterrows():
            st.markdown(f'🔴 **{row["Student"]}** — Average: {row["Average"]}%')
    else:
        st.markdown('<div class="alert-green">✅ No students are critically at risk this exam.</div>', unsafe_allow_html=True)
