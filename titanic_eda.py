# ==============================
# TITANIC DATA CLEANING + EDA
# FINAL VERSION (NO HEATMAP ERROR)
# ==============================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ------------------------------
# Load Dataset
# ------------------------------
train = pd.read_csv("train.csv")
test = pd.read_csv("test.csv")

print("\nMissing Values Before Cleaning:\n")
print(train.isnull().sum())

# ------------------------------
# Data Cleaning
# ------------------------------

# Fill Age
train['Age'].fillna(train['Age'].median(), inplace=True)

# Fill Embarked
train['Embarked'].fillna(train['Embarked'].mode()[0], inplace=True)

# Drop Cabin
train.drop('Cabin', axis=1, inplace=True)

# Convert categorical to numeric
train['Sex'] = train['Sex'].map({'male': 0, 'female': 1})
train['Embarked'] = train['Embarked'].map({'S': 0, 'C': 1, 'Q': 2})

print("\nMissing Values After Cleaning:\n")
print(train.isnull().sum())

# ------------------------------
# Feature Engineering
# ------------------------------
train['FamilySize'] = train['SibSp'] + train['Parch']

sns.set_style("whitegrid")

# ------------------------------
# EDA + SAVE OUTPUT
# ------------------------------

# 1 Survival Count
plt.figure()
sns.countplot(x='Survived', data=train)
plt.title("Survival Count")
plt.savefig("survival_count.png")
plt.close()

# 2 Gender vs Survival
plt.figure()
sns.barplot(x='Sex', y='Survived', data=train)
plt.title("Gender vs Survival")
plt.savefig("gender_survival.png")
plt.close()

# 3 Class vs Survival
plt.figure()
sns.barplot(x='Pclass', y='Survived', data=train)
plt.title("Class vs Survival")
plt.savefig("class_survival.png")
plt.close()

# 4 Age Distribution
plt.figure()
sns.histplot(train['Age'], bins=30, kde=True)
plt.title("Age Distribution")
plt.savefig("age_distribution.png")
plt.close()

# 5 Fare Distribution
plt.figure()
sns.histplot(train['Fare'], bins=30, kde=True)
plt.title("Fare Distribution")
plt.savefig("fare_distribution.png")
plt.close()

# 6 Age vs Survival
plt.figure()
sns.boxplot(x='Survived', y='Age', data=train)
plt.title("Age vs Survival")
plt.savefig("age_vs_survival.png")
plt.close()

# 7 Fare vs Survival
plt.figure()
sns.boxplot(x='Survived', y='Fare', data=train)
plt.title("Fare vs Survival")
plt.savefig("fare_vs_survival.png")
plt.close()

# 8 Family Size vs Survival
plt.figure()
sns.barplot(x='FamilySize', y='Survived', data=train)
plt.title("Family Size vs Survival")
plt.savefig("family_survival.png")
plt.close()

# ------------------------------
# HEATMAP FIX (IMPORTANT)
# ------------------------------

numeric_train = train.select_dtypes(include=['int64', 'float64'])

plt.figure(figsize=(10,6))
sns.heatmap(numeric_train.corr(), annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.savefig("correlation_heatmap.png")
plt.close()

print("\nAll graphs saved successfully!")

# ------------------------------
# INSIGHTS
# ------------------------------

print("\nKey Insights:\n")

print("Overall Survival Rate:", train['Survived'].mean())

print("Female Survival Rate:",
      train[train['Sex'] == 1]['Survived'].mean())

print("Male Survival Rate:",
      train[train['Sex'] == 0]['Survived'].mean())

print("\nSurvival by Class:\n",
      train.groupby('Pclass')['Survived'].mean())

print("\nSurvival by Family Size:\n",
      train.groupby('FamilySize')['Survived'].mean())

print("\nEDA Completed Successfully!")