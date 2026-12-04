# Week 2: Supervised Machine Learning
# Yuva Intern Internship

import numpy as np
from sklearn.linear_model import LinearRegression

X = np.array([[1], [2], [3], [4], [5], [6]])
y = np.array([20, 30, 40, 50, 60, 70])

model = LinearRegression()
model.fit(X, y)

prediction = model.predict([[7]])

print("Supervised Machine Learning")
print("Study Hours: 7")
print("Predicted Marks:", prediction[0])
print("Model training completed successfully!")