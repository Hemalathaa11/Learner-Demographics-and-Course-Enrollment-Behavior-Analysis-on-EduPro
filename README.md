# 🎓 EduPro Learner Analytics Dashboard

A full Streamlit analytics app for the **EduPro Online Learning Platform** — covering learner demographics, course enrollment behavior, and engagement insights.

---

## 📁 Project Structure

```
edupro_project/
├── app.py               ← Main Streamlit dashboard
├── generate_data.py     ← Data generation script
├── users.csv            ← Learner dataset (200 users)
├── courses.csv          ← Course catalog (25 courses)
├── transactions.csv     ← Enrollment transactions (500+ records)
├── requirements.txt     ← Python dependencies
└── README.md
```

---

## 🚀 Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. (Optional) Regenerate data
```bash
python generate_data.py
```

### 3. Run the dashboard
```bash
streamlit run app.py
```

The app opens at **http://localhost:8501**

---

## 📊 Dashboard Features

| Tab | What's Inside |
|-----|--------------|
| **👤 Demographics** | Age histogram, gender donut, learners by age group, gender × age breakdown |
| **📈 Enrollment Trends** | Category bar chart, level pie, monthly trend area chart, delivery type |
| **🎯 Course Preferences** | Gender vs level, gender vs category, age × category stacked bar, top 10 courses |
| **🔥 Heatmaps** | Age × Category, Age × Level, Gender × Category interactive heatmaps |
| **📊 Behavioral Insights** | Courses-per-learner histogram, avg by age, beginner vs advanced line chart, Lorenz concentration curve |

### Sidebar Filters
- Age Group (multi-select)
- Gender (multi-select)
- Course Category & Level (multi-select)
- Date Range slider

---

## 📌 Key KPIs Tracked

| KPI | Description |
|-----|-------------|
| Total Enrollments | Platform-wide engagement volume |
| Active Learners | Unique users who enrolled |
| Avg Courses / Learner | Engagement depth |
| Top Category | Most popular subject area |
| Female Participation % | Inclusivity metric |

---

## 🧠 Analytical Questions Answered

1. **What is the age distribution of learners?** → Demographics tab
2. **How does enrollment vary by age group?** → Heatmaps + Preferences tab
3. **Are there gender-based course selection differences?** → Preferences + Heatmap tab
4. **Which categories attract the most enrollments?** → Enrollment Trends tab
5. **Do beginners prefer certain types/levels?** → Behavioral Insights tab

---

## 🔧 Customization

To connect your **real EduPro data**, replace the three CSV files:
- `users.csv` — must have: `UserID`, `UserName`, `Age`, `Gender`
- `courses.csv` — must have: `CourseID`, `CourseName`, `CourseCategory`, `CourseType`, `CourseLevel`
- `transactions.csv` — must have: `TransactionID`, `UserID`, `CourseID`, `TransactionDate`

---

*Built with Streamlit · Plotly · Pandas*
