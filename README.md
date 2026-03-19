# Employee Performance Prediction 🚀

This project focuses on predicting employee performance using Machine Learning and providing actionable insights to improve organizational outcomes.

---

## 📌 Problem Statement

Employee performance is influenced by multiple factors such as salary growth, work environment, and career progression.  
The goal of this project is to:

- Predict employee performance rating  
- Identify key factors affecting performance  
- Provide actionable recommendations based on predictions  

---

## 📊 Dataset Overview

- Total Records: 1200  
- Features: 25+ (demographics, experience, satisfaction, salary, etc.)  
- Target Variable: PerformanceRating (2, 3, 4)

---

## 🔍 Key Insights

- Salary hike percentage is the most influential factor  
- Work environment and satisfaction significantly impact performance  
- Lack of promotion over time leads to performance decline  

---

## ⚙️ Machine Learning Models Used

- Logistic Regression  
- Decision Tree  
- Random Forest (Final Model)

### 🏆 Best Model: Random Forest
- Accuracy: ~91%  
- Balanced performance across all classes  
- Better handling of non-linear relationships  

---

## 📈 Model Comparison

Model                | Accuracy
---------------------|---------
Random Forest        | ~0.91
Decision Tree        | ~0.88
Logistic Regression  | ~0.76

---

## 🧠 Feature Importance (Top Factors)

- Salary Hike Percentage  
- Environment Satisfaction  
- Years Since Last Promotion  
- Work-Life Balance  
- Experience in Current Role  

---

## 💡 Recommendations

Based on model insights:

- Improve performance-based incentives  
- Enhance workplace environment and engagement  
- Ensure timely promotions and career growth  
- Support better work-life balance  

---

## 🖥️ Streamlit Application

An interactive web app was built using Streamlit to:

- Input employee details  
- Predict performance rating  
- Provide actionable recommendations  

---

## 🚀 How to Run the Project

# Clone repository
git clone <your-repo-link>

# Navigate to project
cd employee-performance-app

# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run app/app.py

---

## 🛠️ Tech Stack

- Python  
- Pandas  
- NumPy  
- Scikit-learn  
- Streamlit  
- Joblib  

---

## 📌 Future Improvements

- Add more advanced models (XGBoost, LightGBM)  
- Improve UI/UX of the application  
- Deploy the app on cloud (Streamlit Cloud / Render)  

---

## 🤝 Connect

If you found this project interesting or have suggestions, feel free to connect!