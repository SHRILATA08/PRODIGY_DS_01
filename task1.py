# Task-01
# Create Histogram and Bar Chart without line/grid

# Import libraries
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv('population.csv')

# Display dataset
print(data.head())

# -----------------------------------------
# Histogram - Age Distribution
# -----------------------------------------

plt.figure(figsize=(8,5))

plt.hist(
    data['Age'],
    bins=10,
    color='skyblue',
    edgecolor='black'
)

plt.title('Age Distribution')
plt.xlabel('Age')
plt.ylabel('Frequency')

# No grid lines
plt.grid(False)

plt.show()

# -----------------------------------------
# Bar Chart - Gender Distribution
# -----------------------------------------

gender_count = data['Gender'].value_counts()

plt.figure(figsize=(6,5))

gender_count.plot(
    kind='bar',
    color=['blue', 'pink'],
    edgecolor='black'
)

plt.title('Gender Distribution')
plt.xlabel('Gender')
plt.ylabel('Count')

# Remove grid lines
plt.grid(False)

# Keep labels straight
plt.xticks(rotation=0)

plt.show()