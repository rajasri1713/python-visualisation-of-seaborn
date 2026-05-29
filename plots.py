import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Sample Data
x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 25, 30]

df = pd.DataFrame({
    'Category': ['A', 'B', 'A', 'B', 'A', 'B', 'A', 'B'],
    'Value': [10, 20, 15, 25, 18, 30, 22, 35]
})

# Create Figure
plt.figure(figsize=(15, 12))

# 1. Line Plot
plt.subplot(3, 3, 1)
plt.plot(x, y)
plt.title("Line Plot")

# 2. Scatter Plot
plt.subplot(3, 3, 2)
plt.scatter(x, y)
plt.title("Scatter Plot")

# 3. Box Plot
plt.subplot(3, 3, 3)
sns.boxplot(y=df['Value'])
plt.title("Box Plot")

# 4. Violin Plot
plt.subplot(3, 3, 4)
sns.violinplot(y=df['Value'])
plt.title("Violin Plot")

# 5. Swarm Plot
plt.subplot(3, 3, 5)
sns.swarmplot(x='Category', y='Value', data=df)
plt.title("Swarm Plot")

# 6. Bar Plot
plt.subplot(3, 3, 6)
sns.barplot(x='Category', y='Value', data=df)
plt.title("Bar Plot")

# 7. Point Plot
plt.subplot(3, 3, 7)
sns.pointplot(x='Category', y='Value', data=df)
plt.title("Point Plot")

# 8. Count Plot
plt.subplot(3, 3, 8)
sns.countplot(x='Category', data=df)
plt.title("Count Plot")

# 9. KDE Plot
plt.subplot(3, 3, 9)
sns.kdeplot(df['Value'], fill=True)
plt.title("KDE Plot")

plt.tight_layout()
plt.show()