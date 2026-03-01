# PRODIGY_DS_02

## 📌 Task 02 - Data Cleaning & Exploratory Data Analysis

This project performs **Data Cleaning** and **Exploratory Data Analysis (EDA)** on the Titanic dataset to identify patterns and relationships influencing passenger survival.

---

## 📂 Dataset Used
- train.csv
- test.csv
- gender_submission.csv

---

## 🛠️ Steps Performed

### 1️⃣ Data Cleaning
- Filled missing Age values using median
- Filled missing Embarked values using mode
- Dropped Cabin column due to excessive missing data
- Converted categorical features (Sex, Embarked) into numeric format

### 2️⃣ Feature Engineering
- Created new feature:
  **FamilySize = SibSp + Parch**

### 3️⃣ Exploratory Data Analysis
The following analyses were performed:

- Survival Count
- Gender vs Survival
- Passenger Class vs Survival
- Age Distribution
- Fare Distribution
- Survival by Age
- Survival by Fare
- Family Size vs Survival
- Correlation Heatmap

---

## 📊 Output Graphs

The following visualizations were generated:

- survival_count.png
- gender_survival.png
- class_survival.png
- age_distribution.png
- fare_distribution.png
- age_vs_survival.png
- fare_vs_survival.png
- family_survival.png
- correlation_heatmap.png

---

## 🔍 Key Insights

- Female passengers had significantly higher survival rates.
- First-class passengers had better survival chances.
- Higher fare increased survival probability.
- Smaller families had better survival outcomes.

---

## 🚀 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

---

## 📌 Conclusion

The analysis shows that survival was strongly influenced by gender, class, and economic status.

Women and upper-class passengers had higher chances of survival, highlighting the social priorities followed during evacuation.

---