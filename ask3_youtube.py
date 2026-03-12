import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os
import sys

# 1. SETUP PATHS
script_dir = os.path.dirname(__file__)
file_path = os.path.join(script_dir, 'USvideos.csv')

# 2. LOAD DATA
try:
    df = pd.read_csv(file_path)
    print("Dataset Loaded Successfully!")
except FileNotFoundError:
    print(f"Error: Could not find file at {file_path}")
    sys.exit()

# 3. COLUMN MAPPING (Matches your terminal output)
# Mapping your specific file columns to the standard variable names 
rename_map = {
    'Views': 'views',
    'Likes': 'likes',
    'New Comments': 'comments'
}
df.rename(columns=rename_map, inplace=True)

# 4. DATA CLEANING
# Ensure numeric conversion for engagement metrics [cite: 114]
cols_to_fix = ['views', 'likes', 'comments']
for col in cols_to_fix:
    df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

# 5. CALCULATE ENGAGEMENT RATE
# Engagement rate = (Likes + Comments) / Views 
df['engagement_rate'] = (df['likes'] + df['comments']) / (df['views'] + 1)

# 6. VISUALIZATION 
plt.figure(figsize=(12, 6))

# Subplot 1: Views vs Likes Scatter Plot 
plt.subplot(1, 2, 1)
sns.scatterplot(data=df, x='views', y='likes', alpha=0.6, color='red')
plt.title('YouTube Performance: Views vs. Likes')

# Subplot 2: Engagement Rate Distribution
plt.subplot(1, 2, 2)
sns.histplot(df['engagement_rate'], bins=30, kde=True, color='purple')
plt.title('User Engagement Rate Distribution')

plt.tight_layout()
plt.show()

# 7. PERFORMANCE INSIGHTS [cite: 117]
print("\n--- Performance Insights ---")
print(f"Total Views: {df['views'].sum():,.0f}")
print(f"Average Engagement Rate: {df['engagement_rate'].mean():.4%}")