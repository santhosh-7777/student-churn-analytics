# 🎓 Student Churn Prediction & Retention Analytics Platform

## Overview

Student dropout is a major challenge for educational institutions and EdTech platforms. This project uses Machine Learning to identify students at risk of dropping out and provides actionable retention recommendations.

The platform combines predictive analytics, interactive dashboards, and business-focused insights to support proactive student intervention strategies.

---

## Features

### 📊 Analytics Dashboard

* Total Students Overview
* Dropout Rate Analysis
* Feature Importance Visualization
* Student Dataset Insights

### 🎯 Student Churn Prediction

* Predict Dropout Risk
* Risk Probability Scoring
* High / Medium / Low Risk Classification
* Bulk CSV Prediction

### 💡 Retention Recommendations

* Personalized Intervention Strategies
* Student Support Recommendations
* Engagement Improvement Suggestions

---

## Dataset

Dataset Used:

**Student Dropout and Academic Success Dataset**

Dataset Size:

* 4,424 Students
* Academic Attributes
* Demographic Attributes
* Financial Attributes

Target Variable:

* Dropout
* Graduate
* Enrolled

Converted into Binary Classification:

* Dropout → 1
* Graduate / Enrolled → 0

---

## Machine Learning Pipeline

### Data Processing

* Data Loading
* Target Transformation
* Feature Selection

### Model Training

Algorithm Used:

* Random Forest Classifier

### Model Performance

Accuracy:

* 86.2%

---

## Tech Stack

### Backend

* Python
* Pandas
* NumPy
* Scikit-Learn
* Joblib

### Dashboard

* Streamlit

### Version Control

* Git
* GitHub

---

## Project Structure

```text
student-churn-analytics/
│
├── dashboard/
│   ├── app.py
│   └── pages/
│
├── data/
│   └── raw/
│
├── models/
│
├── src/
│   ├── train_model.py
│   ├── predict.py
│   ├── evaluate_model.py
│   ├── feature_engineering.py
│   ├── data_preprocessing.py
│   ├── config.py
│   └── utils.py
│
├── README.md
└── requirements.txt
```

## Running the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Run dashboard:

```bash
streamlit run dashboard/app.py
```

Train model:

```bash
python src/train_model.py
```

---
