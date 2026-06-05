import streamlit as st

st.set_page_config(
    page_title="Student Churn Analytics",
    layout="wide"
)

st.title("🎓 Student Churn Prediction & Retention Analytics")

st.markdown("""
### Overview

This platform uses Machine Learning to identify students at risk of dropping out and provides retention recommendations.

### Objectives

- Predict student dropout risk
- Analyze factors influencing churn
- Support intervention strategies
- Improve student retention

### Modules

📊 Analytics Dashboard

🎯 Student Prediction

💡 Retention Recommendations

Use the sidebar to navigate through the platform.
""")

st.divider()

col1, col2, col3 = st.columns(3)

col1.metric(
    "Dataset Size",
    "4,424 Students"
)

col2.metric(
    "Model Accuracy",
    "86.2%"
)

col3.metric(
    "Target Variable",
    "Dropout"
)

st.divider()

st.subheader("💼 Business Impact")

st.markdown("""
### Why this matters

- Identify at-risk students early
- Improve course completion rates
- Reduce student churn
- Increase platform retention
- Improve learning outcomes

### Use Cases

- EdTech Platforms
- Universities
- Online Learning Systems
- Training Institutes
- Learning & Development Teams
""")