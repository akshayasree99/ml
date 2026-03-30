import pandas as pd
from sklearn.model_selection import LineaeRRegression
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('your_dataset.csv')  # Replace with your file path

# Display first few rows
print(df.head())

# Select features and target
X = df[['area', 'location', 'bedrooms', 'bathrooms']]
y = df['price']

# Train model
model = LinearRegression()
model.fit(X, y)

# Visualize results
plt.scatter(df['area'], y, color='blue', label='Actual')
plt.plot(df['area'], model.predict(X), color='red', label='Predicted')
plt.xlabel('Area')
plt.ylabel('Price')
plt.legend()
plt.show()