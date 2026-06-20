import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="EduPro Analytics",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;600;700&family=DM+Serif+Display&display=swap');

html, body, [class*="css"] { font-family: 'Space Grotesk', sans-serif; }

.main { background: #0d1117; }
.stApp { background: linear-gradient(135deg, #0d1117 0%, #161b22 100%); }

/* Header */
.hero-title {
    font-family: 'DM Serif Display', serif;
    font-size: 2.8rem;
    color: #e6edf3;
    margin-bottom: 0;
}
.hero-sub {
    color: #8b949e;
    font-size: 1rem;
    margin-top: 4px;
}

/* KPI Cards */
.kpi-card {
    background: linear-gradient(135deg, #161b22, #1c2128);
    border: 1px solid #30363d;
    border-radius: 12px;
    padding: 20px 24px;
    text-align: center;
    transition: border-color 0.2s;
}
.kpi-card:hover { border-color: #58a6ff; }
.kpi-value {
    font-size: 2.2rem;
    font-weight: 700;
    color: #58a6ff;
    line-height: 1;
}
.kpi-label {
    font-size: 0.78rem;
    color: #8b949e;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-top: 6px;
}

/* Section headers */
.section-header {
    font-family: 'DM Serif Display', serif;
    font-size: 1.4rem;
    color: #e6edf3;
    border-left: 4px solid #58a6ff;
    padding-left: 12px;
    margin: 32px 0 16px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #161b22 !important;
    border-right: 1px solid #30363d;
}
[data-testid="stSidebar"] * { color: #e6edf3 !important; }

/* Metric delta */
.metric-accent { color: #3fb950; }
</style>
""", unsafe_allow_html=True)

# ── Load Data ────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    users = pd.read_csv("users.csv")
    courses = pd.read_csv("courses.csv")
    transactions = pd.read_csv("transactions.csv")
    transactions["TransactionDate"] = pd.to_datetime(transactions["TransactionDate"])

    # Join all tables
    df = transactions.merge(users, on="UserID").merge(courses, on="CourseID")

    # Age bands
    bins = [0, 17, 25, 35, 45, 100]
    labels = ["<18", "18–25", "26–35", "36–45", "45+"]
    df["AgeGroup"] = pd.cut(df["Age"], bins=bins, labels=labels)
    users["AgeGroup"] = pd.cut(users["Age"], bins=bins, labels=labels)
    return users, courses, transactions, df

users, courses, transactions, df = load_data()

# ── Sidebar Filters ──────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🎓 EduPro")
    st.markdown("**Learner Analytics Dashboard**")
    st.divider()

    st.markdown("### Filters")

    age_groups = ["All"] + list(df["AgeGroup"].cat.categories)
    sel_age = st.multiselect("Age Group", age_groups[1:], default=age_groups[1:])

    genders = df["Gender"].unique().tolist()
    sel_gender = st.multiselect("Gender", genders, default=genders)

    categories = df["CourseCategory"].unique().tolist()
    sel_cat = st.multiselect("Course Category", categories, default=categories)

    levels = df["CourseLevel"].unique().tolist()
    sel_level = st.multiselect("Course Level", levels, default=levels)

    st.divider()
    date_range = st.date_input(
        "Date Range",
        value=[df["TransactionDate"].min(), df["TransactionDate"].max()],
        min_value=df["TransactionDate"].min(),
        max_value=df["TransactionDate"].max(),
    )

# Apply filters
fdf = df.copy()
if sel_age:
    fdf = fdf[fdf["AgeGroup"].isin(sel_age)]
if sel_gender:
    fdf = fdf[fdf["Gender"].isin(sel_gender)]
if sel_cat:
    fdf = fdf[fdf["CourseCategory"].isin(sel_cat)]
if sel_level:
    fdf = fdf[fdf["CourseLevel"].isin(sel_level)]
if len(date_range) == 2:
    fdf = fdf[(fdf["TransactionDate"].dt.date >= date_range[0]) &
              (fdf["TransactionDate"].dt.date <= date_range[1])]

# ── Header ───────────────────────────────────────────────────────────────────
st.markdown('<div class="hero-title">📚 EduPro Learner Intelligence</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">Descriptive analytics · Demographic insights · Enrollment behavior</div>', unsafe_allow_html=True)
st.markdown("---")

# ── KPI Cards ────────────────────────────────────────────────────────────────
k1, k2, k3, k4, k5 = st.columns(5)

total_enroll = len(fdf)
unique_learners = fdf["UserID"].nunique()
avg_courses = round(fdf.groupby("UserID").size().mean(), 1)
top_cat = fdf["CourseCategory"].value_counts().idxmax() if len(fdf) > 0 else "N/A"
female_pct = round((fdf[fdf["Gender"]=="Female"]["UserID"].nunique() / unique_learners * 100), 1) if unique_learners > 0 else 0

for col, val, label in zip(
    [k1, k2, k3, k4, k5],
    [f"{total_enroll:,}", f"{unique_learners:,}", f"{avg_courses}", top_cat, f"{female_pct}%"],
    ["Total Enrollments", "Active Learners", "Avg Courses/Learner", "Top Category", "Female Participation"]
):
    col.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">{val}</div>
        <div class="kpi-label">{label}</div>
    </div>
    """, unsafe_allow_html=True)

# ── TAB Layout ───────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "👤 Demographics", "📈 Enrollment Trends", "🎯 Course Preferences",
    "🔥 Heatmaps", "📊 Behavioral Insights"
])

COLORS = {
    "blue":    "#58a6ff",
    "green":   "#3fb950",
    "purple":  "#bc8cff",
    "orange":  "#f78166",
    "yellow":  "#e3b341",
    "teal":    "#39d353",
}
CHART_THEME = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(22,27,34,0.8)",
    font=dict(color="#8b949e", family="Space Grotesk"),
    xaxis=dict(gridcolor="#21262d", linecolor="#30363d"),
    yaxis=dict(gridcolor="#21262d", linecolor="#30363d"),
)

# ────────────────────────────────────────────────────────────────────────────
# TAB 1 — DEMOGRAPHICS
# ────────────────────────────────────────────────────────────────────────────
with tab1:
    st.markdown('<div class="section-header">Learner Demographics Overview</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    # Age distribution histogram
    with c1:
        fig = px.histogram(
            users, x="Age", nbins=20,
            title="Age Distribution of All Learners",
            color_discrete_sequence=[COLORS["blue"]],
        )
        fig.update_layout(**CHART_THEME, title_font_color="#e6edf3", bargap=0.1)
        st.plotly_chart(fig, use_container_width=True)

    # Gender donut
    with c2:
        gender_counts = fdf.groupby("Gender")["UserID"].nunique().reset_index()
        gender_counts.columns = ["Gender", "Count"]
        fig = px.pie(
            gender_counts, values="Count", names="Gender",
            title="Gender Distribution (Active Learners)",
            hole=0.55,
            color_discrete_sequence=[COLORS["blue"], COLORS["purple"]],
        )
        fig.update_layout(**CHART_THEME, title_font_color="#e6edf3",
                          legend=dict(font=dict(color="#e6edf3")))
        st.plotly_chart(fig, use_container_width=True)

    c3, c4 = st.columns(2)

    # Age group bar
    with c3:
        age_grp = fdf.groupby("AgeGroup", observed=True)["UserID"].nunique().reset_index()
        age_grp.columns = ["AgeGroup", "Learners"]
        fig = px.bar(
            age_grp, x="AgeGroup", y="Learners",
            title="Unique Learners by Age Group",
            color="Learners",
            color_continuous_scale=["#1c2128", COLORS["blue"]],
        )
        fig.update_layout(**CHART_THEME, title_font_color="#e6edf3",
                          coloraxis_showscale=False)
        st.plotly_chart(fig, use_container_width=True)

    # Gender × Age group grouped bar
    with c4:
        ga = fdf.groupby(["AgeGroup","Gender"], observed=True)["UserID"].nunique().reset_index()
        ga.columns = ["AgeGroup","Gender","Learners"]
        fig = px.bar(
            ga, x="AgeGroup", y="Learners", color="Gender", barmode="group",
            title="Learners by Age Group & Gender",
            color_discrete_map={"Male": COLORS["blue"], "Female": COLORS["purple"]},
        )
        fig.update_layout(**CHART_THEME, title_font_color="#e6edf3",
                          legend=dict(font=dict(color="#e6edf3")))
        st.plotly_chart(fig, use_container_width=True)

# ────────────────────────────────────────────────────────────────────────────
# TAB 2 — ENROLLMENT TRENDS
# ────────────────────────────────────────────────────────────────────────────
with tab2:
    st.markdown('<div class="section-header">Enrollment Distribution & Trends</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:
        cat_counts = fdf["CourseCategory"].value_counts().reset_index()
        cat_counts.columns = ["Category","Enrollments"]
        fig = px.bar(
            cat_counts.sort_values("Enrollments"),
            x="Enrollments", y="Category", orientation="h",
            title="Enrollments by Course Category",
            color="Enrollments",
            color_continuous_scale=["#1c2128", COLORS["green"]],
        )
        fig.update_layout(**CHART_THEME, title_font_color="#e6edf3",
                          coloraxis_showscale=False)
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        level_counts = fdf["CourseLevel"].value_counts().reset_index()
        level_counts.columns = ["Level","Enrollments"]
        fig = px.pie(
            level_counts, values="Enrollments", names="Level",
            title="Course Level Preference",
            hole=0.5,
            color_discrete_sequence=[COLORS["green"], COLORS["yellow"], COLORS["orange"]],
        )
        fig.update_layout(**CHART_THEME, title_font_color="#e6edf3",
                          legend=dict(font=dict(color="#e6edf3")))
        st.plotly_chart(fig, use_container_width=True)

    # Monthly enrollment trend
    monthly = fdf.set_index("TransactionDate").resample("ME")["TransactionID"].count().reset_index()
    monthly.columns = ["Month","Enrollments"]
    fig = px.area(
        monthly, x="Month", y="Enrollments",
        title="Monthly Enrollment Trend",
        color_discrete_sequence=[COLORS["blue"]],
    )
    fig.update_traces(fill="tozeroy", fillcolor="rgba(88,166,255,0.15)")
    fig.update_layout(**CHART_THEME, title_font_color="#e6edf3")
    st.plotly_chart(fig, use_container_width=True)

    # Course type breakdown
    type_counts = fdf["CourseType"].value_counts().reset_index()
    type_counts.columns = ["CourseType","Enrollments"]
    fig = px.bar(
        type_counts, x="CourseType", y="Enrollments",
        title="Enrollments by Course Delivery Type",
        color="CourseType",
        color_discrete_sequence=[COLORS["blue"], COLORS["teal"], COLORS["purple"]],
    )
    fig.update_layout(**CHART_THEME, title_font_color="#e6edf3", showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

# ────────────────────────────────────────────────────────────────────────────
# TAB 3 — COURSE PREFERENCES
# ────────────────────────────────────────────────────────────────────────────
with tab3:
    st.markdown('<div class="section-header">Demographics × Course Preferences</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:
        # Gender vs Course Level
        gl = fdf.groupby(["Gender","CourseLevel"])["TransactionID"].count().reset_index()
        gl.columns = ["Gender","Level","Enrollments"]
        fig = px.bar(
            gl, x="Level", y="Enrollments", color="Gender", barmode="group",
            title="Gender vs Course Level",
            color_discrete_map={"Male": COLORS["blue"], "Female": COLORS["purple"]},
        )
        fig.update_layout(**CHART_THEME, title_font_color="#e6edf3",
                          legend=dict(font=dict(color="#e6edf3")))
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        # Gender vs Category
        gc = fdf.groupby(["Gender","CourseCategory"])["TransactionID"].count().reset_index()
        gc.columns = ["Gender","Category","Enrollments"]
        fig = px.bar(
            gc, x="Enrollments", y="Category", color="Gender",
            orientation="h", barmode="group",
            title="Gender vs Course Category",
            color_discrete_map={"Male": COLORS["blue"], "Female": COLORS["purple"]},
        )
        fig.update_layout(**CHART_THEME, title_font_color="#e6edf3",
                          legend=dict(font=dict(color="#e6edf3")))
        st.plotly_chart(fig, use_container_width=True)

    # Age group vs Category stacked bar
    agc = fdf.groupby(["AgeGroup","CourseCategory"], observed=True)["TransactionID"].count().reset_index()
    agc.columns = ["AgeGroup","Category","Enrollments"]
    fig = px.bar(
        agc, x="AgeGroup", y="Enrollments", color="Category",
        title="Course Category Preference by Age Group",
        color_discrete_sequence=px.colors.qualitative.Bold,
    )
    fig.update_layout(**CHART_THEME, title_font_color="#e6edf3",
                      legend=dict(font=dict(color="#e6edf3")))
    st.plotly_chart(fig, use_container_width=True)

    # Top 10 courses
    top10 = fdf["CourseName"].value_counts().head(10).reset_index()
    top10.columns = ["Course","Enrollments"]
    fig = px.bar(
        top10.sort_values("Enrollments"),
        x="Enrollments", y="Course", orientation="h",
        title="Top 10 Most Enrolled Courses",
        color="Enrollments",
        color_continuous_scale=["#1c2128", COLORS["orange"]],
    )
    fig.update_layout(**CHART_THEME, title_font_color="#e6edf3", coloraxis_showscale=False)
    st.plotly_chart(fig, use_container_width=True)

# ────────────────────────────────────────────────────────────────────────────
# TAB 4 — HEATMAPS
# ────────────────────────────────────────────────────────────────────────────
with tab4:
    st.markdown('<div class="section-header">Heatmap Analysis</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:
        pivot1 = fdf.groupby(["AgeGroup","CourseCategory"], observed=True)["TransactionID"].count().unstack(fill_value=0)
        fig = px.imshow(
            pivot1,
            title="Age Group × Course Category Heatmap",
            color_continuous_scale=["#1c2128","#0d419d", COLORS["blue"]],
            text_auto=True,
            aspect="auto",
        )
        fig.update_layout(**CHART_THEME, title_font_color="#e6edf3")
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        pivot2 = fdf.groupby(["AgeGroup","CourseLevel"], observed=True)["TransactionID"].count().unstack(fill_value=0)
        fig = px.imshow(
            pivot2,
            title="Age Group × Course Level Heatmap",
            color_continuous_scale=["#1c2128","#2d6a4f", COLORS["green"]],
            text_auto=True,
            aspect="auto",
        )
        fig.update_layout(**CHART_THEME, title_font_color="#e6edf3")
        st.plotly_chart(fig, use_container_width=True)

    # Gender × Category heatmap full width
    pivot3 = fdf.groupby(["Gender","CourseCategory"])["TransactionID"].count().unstack(fill_value=0)
    fig = px.imshow(
        pivot3,
        title="Gender × Course Category Heatmap",
        color_continuous_scale=["#1c2128","#6e2d8b", COLORS["purple"]],
        text_auto=True,
        aspect="auto",
    )
    fig.update_layout(**CHART_THEME, title_font_color="#e6edf3")
    st.plotly_chart(fig, use_container_width=True)

# ────────────────────────────────────────────────────────────────────────────
# TAB 5 — BEHAVIORAL INSIGHTS
# ────────────────────────────────────────────────────────────────────────────
with tab5:
    st.markdown('<div class="section-header">Behavioral Patterns & Engagement</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:
        # Courses per learner distribution
        cpl = fdf.groupby("UserID")["CourseID"].count().reset_index()
        cpl.columns = ["UserID","CourseCount"]
        fig = px.histogram(
            cpl, x="CourseCount", nbins=10,
            title="Distribution: Courses per Learner",
            color_discrete_sequence=[COLORS["teal"]],
        )
        fig.update_layout(**CHART_THEME, title_font_color="#e6edf3", bargap=0.1)
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        # Avg courses per age group
        avg_cpl = fdf.groupby(["UserID","AgeGroup"], observed=True)["CourseID"].count().reset_index()
        avg_cpl.columns = ["UserID","AgeGroup","CourseCount"]
        avg_by_age = avg_cpl.groupby("AgeGroup", observed=True)["CourseCount"].mean().reset_index()
        fig = px.bar(
            avg_by_age, x="AgeGroup", y="CourseCount",
            title="Avg Courses per Learner by Age Group",
            color="CourseCount",
            color_continuous_scale=["#1c2128", COLORS["yellow"]],
        )
        fig.update_layout(**CHART_THEME, title_font_color="#e6edf3", coloraxis_showscale=False)
        st.plotly_chart(fig, use_container_width=True)

    c3, c4 = st.columns(2)

    with c3:
        # Beginner vs Advanced by age
        ba = fdf[fdf["CourseLevel"].isin(["Beginner","Advanced"])]
        ba_grp = ba.groupby(["AgeGroup","CourseLevel"], observed=True)["TransactionID"].count().reset_index()
        fig = px.line(
            ba_grp, x="AgeGroup", y="TransactionID", color="CourseLevel",
            title="Beginner vs Advanced: Enrollment by Age",
            markers=True,
            color_discrete_map={"Beginner": COLORS["green"], "Advanced": COLORS["orange"]},
        )
        fig.update_layout(**CHART_THEME, title_font_color="#e6edf3",
                          legend=dict(font=dict(color="#e6edf3")))
        st.plotly_chart(fig, use_container_width=True)

    with c4:
        # Monthly enrollment by gender
        mgen = fdf.set_index("TransactionDate").groupby(
            [pd.Grouper(freq="ME"), "Gender"]
        )["TransactionID"].count().reset_index()
        mgen.columns = ["Month","Gender","Enrollments"]
        fig = px.line(
            mgen, x="Month", y="Enrollments", color="Gender",
            title="Monthly Enrollment Trend by Gender",
            markers=False,
            color_discrete_map={"Male": COLORS["blue"], "Female": COLORS["purple"]},
        )
        fig.update_layout(**CHART_THEME, title_font_color="#e6edf3",
                          legend=dict(font=dict(color="#e6edf3")))
        st.plotly_chart(fig, use_container_width=True)

    # ── Engagement concentration (80/20 rule) ───────────────────────────────
    st.markdown('<div class="section-header">Learner Engagement Concentration</div>', unsafe_allow_html=True)
    enroll_dist = fdf.groupby("UserID")["CourseID"].count().sort_values(ascending=False).reset_index()
    enroll_dist.columns = ["UserID","Enrollments"]
    enroll_dist["CumEnroll"] = enroll_dist["Enrollments"].cumsum()
    enroll_dist["CumPct"] = enroll_dist["CumEnroll"] / enroll_dist["Enrollments"].sum() * 100
    enroll_dist["LearnerPct"] = (enroll_dist.index + 1) / len(enroll_dist) * 100

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=enroll_dist["LearnerPct"], y=enroll_dist["CumPct"],
        mode="lines", fill="tozeroy",
        name="Cumulative Enrollment %",
        line=dict(color=COLORS["blue"], width=2),
        fillcolor="rgba(88,166,255,0.1)",
    ))
    fig.add_trace(go.Scatter(
        x=[0,100], y=[0,100], mode="lines",
        name="Perfect equality",
        line=dict(color="#30363d", dash="dash"),
    ))
    fig.update_layout(
        **CHART_THEME,
        title="Enrollment Concentration Curve (Lorenz Curve)",
        title_font_color="#e6edf3",
        xaxis_title="% of Learners",
        yaxis_title="% of Enrollments",
        legend=dict(font=dict(color="#e6edf3")),
    )
    st.plotly_chart(fig, use_container_width=True)

# ── Footer ───────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<div style='text-align:center; color:#8b949e; font-size:0.8rem;'>"
    "EduPro Learner Intelligence Dashboard · Built with Streamlit & Plotly"
    "</div>",
    unsafe_allow_html=True
)
