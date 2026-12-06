# Student Marks Prediction
# Machine Learning using Linear Regression

import numpy as np
from sklearn.linear_model import LinearRegression

# Sample student data
# Study hours and marks
study_hours = np.array([
    [1], [2], [3], [4], [5],
    [6], [7], [8], [9], [10]
])

marks = np.array([
    20, 25, 35, 40, 50,
    60, 65, 75, 85, 95
])

# Create and train the model
model = LinearRegression()
model.fit(study_hours, marks)

print("================================")
print("     STUDENT MARKS PREDICTION")
print("================================")

# Get input from user
hours = float(input("Enter study hours: "))

# Predict marks
predicted_marks = model.predict([[hours]])

# Display result
print("\nStudy Hours:", hours)
print("Predicted Marks:", round(predicted_marks[0], 2))

if predicted_marks[0] >= 90:
    print("Performance: Excellent")
elif predicted_marks[0] >= 75:
    print("Performance: Very Good")
elif predicted_marks[0] >= 50:
    print("Performance: Good")
else:
    print("Performance: Needs Improvement")