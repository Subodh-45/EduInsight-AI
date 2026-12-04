import streamlit as st
import pandas as pd
import numpy as np
import joblib
from pathlib import Path

st.set_page_config(
    page_title="EduInsight AI",
    page_icon="🎓",
    layout="wide"
)

model = joblib.load(
    Path(__file__).parent / "eduinsight_model.pkl"
)

st.title("🎓 EduInsight AI")
st.subheader("Intelligent Student Performance Analysis System")

st.sidebar.header("Student Details")

study_hours = st.sidebar.slider(
    "Daily Study Hours", 1, 9, 5
)

attendance = st.sidebar.slider(
    "Attendance (%)", 0, 100, 80
)

previous_marks = st.sidebar.slider(
    "Previous Marks", 0, 100, 70
)

sleep_hours = st.sidebar.slider(
    "Daily Sleep Hours", 4, 10, 7
)

target_marks = st.sidebar.slider(
    "Target Marks", 0, 100, 90
)

input_data = pd.DataFrame({
    "Study_Hours": [study_hours],
    "Attendance": [attendance],
    "Previous_Marks": [previous_marks],
    "Sleep_Hours": [sleep_hours]
})

prediction = float(model.predict(input_data)[0])
predicted_marks = np.clip(prediction, 0, 100)

st.header("Academic Performance Prediction")

col1, col2, col3 = st.columns(3)

col1.metric("Predicted Marks", f"{predicted_marks:.2f}")
col2.metric("Target Marks", target_marks)
col3.metric("Marks Gap", f"{max(0, target_marks - predicted_marks):.2f}")

st.progress(float(predicted_marks / 100))

st.header("Academic Risk Analysis")

if predicted_marks < 40:
    risk = "High Risk"
    st.error("High Risk: Immediate improvement required.")

elif predicted_marks < 60:
    risk = "Moderate Risk"
    st.warning("Moderate Risk: More academic focus required.")

elif predicted_marks < 80:
    risk = "Low Risk"
    st.info("Low Risk: Good performance, keep improving.")

else:
    risk = "Excellent Performance"
    st.success("Excellent academic performance!")

st.header("Personalized Recommendations")

recommendations = []

if study_hours < 5:
    recommendations.append(
        "Increase daily study hours."
    )

if attendance < 75:
    recommendations.append(
        "Improve classroom attendance."
    )

if previous_marks < 60:
    recommendations.append(
        "Focus on weak subjects and basic concepts."
    )

if sleep_hours < 7:
    recommendations.append(
        "Maintain adequate sleep for better concentration."
    )

if predicted_marks < target_marks:
    recommendations.append(
        "Follow a consistent study schedule."
    )

if recommendations:
    for recommendation in recommendations:
        st.write("- " + recommendation)
else:
    st.success("Keep maintaining your academic habits!")

st.header("Target Marks Calculator")

marks_gap = max(0, target_marks - predicted_marks)

study_index = list(model.feature_names_in_).index("Study_Hours")

study_coefficient = float(model.coef_[study_index])

required_hours = float(study_hours)

if marks_gap == 0:
    st.success("Your predicted marks meet your target!")

elif study_coefficient > 0:
    required_hours = study_hours + (
        (target_marks - prediction) / study_coefficient
    )

    if required_hours <= 9:
        st.metric(
            "Required Daily Study Hours",
            f"{required_hours:.2f} hrs"
        )

        st.metric(
            "Additional Study Hours",
            f"{required_hours - study_hours:.2f} hrs"
        )

    else:
        st.warning(
            "Improve other academic factors along with study hours."
        )

else:
    st.warning("Unable to estimate required study hours.")

st.header("Target Marks Calculator")

marks_gap = max(0, target_marks - predicted_marks)

study_index = list(model.feature_names_in_).index("Study_Hours")

study_coefficient = float(model.coef_[study_index])

required_hours = float(study_hours)

if marks_gap == 0:
    st.success("Your predicted marks meet your target!")

elif study_coefficient > 0:
    required_hours = study_hours + (
        (target_marks - prediction) / study_coefficient
    )

    if required_hours <= 9:
        st.metric(
            "Required Daily Study Hours",
            f"{required_hours:.2f} hrs"
        )

        st.metric(
            "Additional Study Hours",
            f"{required_hours - study_hours:.2f} hrs"
        )

    else:
        st.warning(
            "Improve other academic factors along with study hours."
        )

else:
    st.warning("Unable to estimate required study hours.")

st.header("Personalized 7-Day Study Timetable")

daily_hours = study_hours

if predicted_marks < target_marks and study_coefficient > 0:
    daily_hours = min(9, required_hours)

days = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

timetable = pd.DataFrame({
    "Day": days,
    "Concept Learning": [round(daily_hours * 0.4, 2)] * 7,
    "Practice": [round(daily_hours * 0.3, 2)] * 7,
    "Revision": [round(daily_hours * 0.2, 2)] * 7,
    "Self Assessment": [round(daily_hours * 0.1, 2)] * 7,
    "Total Hours": [round(daily_hours, 2)] * 7
})

st.dataframe(timetable, use_container_width=True)

st.caption("All study durations are in hours.")
