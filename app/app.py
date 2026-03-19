import streamlit as st
import pandas as pd
import joblib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model = joblib.load(os.path.join(BASE_DIR, '../model/rf_model.pkl'))
features = joblib.load(os.path.join(BASE_DIR, '../model/features.pkl'))

st.title("Employee Performance Prediction")
st.markdown("### Enter Employee Details")
st.markdown("---")

# ================= BASIC INFO =================
st.markdown("### Basic Information")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", 18, 60, 30)
    distance = st.number_input("Distance From Home", 0, 50, 5)
    education_level = st.slider("Education Level", 1, 5, 3)

with col2:
    job_level = st.slider("Job Level", 1, 5, 2)
    gender = st.selectbox("Gender", ["Male", "Female"])
    overtime = st.selectbox("OverTime", ["Yes", "No"])
    business_travel = st.selectbox(
        "Business Travel",
        ["Non-Travel", "Travel_Rarely", "Travel_Frequently"]
    )

# ================= SATISFACTION =================
st.markdown("### Satisfaction Metrics")

col1, col2 = st.columns(2)

with col1:
    env_satisfaction = st.slider("Environment Satisfaction", 1, 4, 3)
    job_satisfaction = st.slider("Job Satisfaction", 1, 4, 3)

with col2:
    work_life_balance = st.slider("Work Life Balance", 1, 4, 3)

# ================= EXPERIENCE =================
st.markdown("### Experience Details")

col1, col2 = st.columns(2)

with col1:
    total_exp = st.number_input("Total Work Experience", 0, 40, 5)
    years_company = st.number_input("Years at Company", 0, 40, 3)
    years_role = st.number_input("Years in Current Role", 0, 20, 2)

with col2:
    years_promo = st.number_input("Years Since Last Promotion", 0, 15, 1)
    years_manager = st.number_input("Years with Current Manager", 0, 20, 2)

# ================= SALARY =================
st.markdown("### Salary Details")

col1, col2 = st.columns(2)

with col1:
    salary_hike = st.slider("Last Salary Hike %", 10, 30, 15)

with col2:
    hourly_rate = st.number_input("Hourly Rate", 10, 100, 50)

# ================= INVOLVEMENT =================
st.markdown("### Involvement & Training")

col1, col2 = st.columns(2)

with col1:
    job_involvement = st.slider("Job Involvement", 1, 4, 3, key='job_inv')
    relationship_satisfaction = st.slider("Relationship Satisfaction", 1, 4, 3, key='rel_sat')

with col2:
    training_times = st.slider("Training Times Last Year", 0, 6, 2)
    num_companies = st.number_input("Number of Companies Worked", 0, 10, 2, key='num_comp')

# ================= BUTTON =================
st.markdown("---")
predict_btn = st.button("🔍 Predict Performance")

# ================= PREDICTION =================
if predict_btn:

    input_dict = {
        'Age': age,
        'DistanceFromHome': distance,
        'EmpEducationLevel': education_level,
        'EmpJobLevel': job_level,
        'Gender': 1 if gender == "Male" else 0,
        'OverTime': 1 if overtime == "Yes" else 0,
        'BusinessTravelFrequency': {
            "Non-Travel": 0,
            "Travel_Rarely": 1,
            "Travel_Frequently": 2
        }[business_travel],

        'EmpEnvironmentSatisfaction': env_satisfaction,
        'EmpJobSatisfaction': job_satisfaction,
        'EmpWorkLifeBalance': work_life_balance,
        'TotalWorkExperienceInYears': total_exp,
        'ExperienceYearsAtThisCompany': years_company,
        'ExperienceYearsInCurrentRole': years_role,
        'YearsSinceLastPromotion': years_promo,
        'YearsWithCurrManager': years_manager,
        'EmpLastSalaryHikePercent': salary_hike,
        'EmpHourlyRate': hourly_rate,
        'EmpJobInvolvement': job_involvement,
        'EmpRelationshipSatisfaction': relationship_satisfaction,
        'TrainingTimesLastYear': training_times,
        'NumCompaniesWorked': num_companies
    }

    input_df = pd.DataFrame([input_dict])

    # align features
    for col in features:
        if col not in input_df.columns:
            input_df[col] = 0

    input_df = input_df[features]

    # prediction
    prediction = model.predict(input_df)[0]

    # ================= OUTPUT =================
    st.markdown("---")
    st.subheader("Predicted Performance Rating")

    # metric display
    st.metric(label="Performance Rating", value=prediction)

    # colored result
    if prediction == 2:
        st.error(f"Low Performance (Rating: {prediction})")
        st.write("This employee is at risk of low performance. Immediate intervention is recommended.")

    elif prediction == 3:
        st.warning(f"Average Performance (Rating: {prediction})")
        st.write("This employee shows stable performance with room for improvement.")

    else:
        st.success(f"High Performance (Rating: {prediction})")
        st.write("This employee is performing well and should be retained and rewarded.")

    # ================= RECOMMENDATIONS =================
    st.subheader("Recommendations")

    recommendations = []

    if env_satisfaction <= 2:
        recommendations.append("Improve work environment and employee engagement")

    if salary_hike < 15:
        recommendations.append("Consider increasing performance-based incentives")

    if years_promo > 3:
        recommendations.append("Provide promotion or role change opportunities to avoid stagnation")

    if work_life_balance <= 2:
        recommendations.append("Improve work-life balance through flexible policies")

    if total_exp > 10 and prediction == 2:
        recommendations.append("Consider re-skilling or role realignment for experienced employees")

    recommendations = list(set(recommendations))

    if recommendations:
        for rec in recommendations:
            st.write(f"• {rec}")
    else:
        st.success("Employee conditions look good. No major interventions needed.")