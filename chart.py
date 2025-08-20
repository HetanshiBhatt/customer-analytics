import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# --- 1. Data Generation ---
# Generate realistic synthetic data for customer engagement patterns.
np.random.seed(42) # for reproducibility
num_customers = 200

data = {
    'Purchase Freq. (Monthly)': np.random.poisson(5, num_customers),
    'Website Visits (Weekly)': np.random.poisson(15, num_customers),
    'Avg. Session (Mins)': np.random.normal(10, 3, num_customers),
    'Support Tickets (Quarterly)': np.random.poisson(2, num_customers),
    'Avg. Purchase Value ($)': np.random.normal(50, 15, num_customers)
}

df = pd.DataFrame(data)

# Introduce some plausible correlations
# Higher visit frequency often correlates with higher purchase frequency
df['Purchase Freq. (Monthly)'] += (df['Website Visits (Weekly)'] // 5)
# Higher purchase value often correlates with longer sessions
df['Avg. Purchase Value ($)'] += (df['Avg. Session (Mins)'] * 1.5)
# More purchases can lead to more support tickets
df['Support Tickets (Quarterly)'] += (df['Purchase Freq. (Monthly)'] // 4)

# --- 2. Create Correlation Matrix ---
corr_matrix = df.corr()

# --- 3. Style and Create Heatmap ---
# Set a professional style for the plot
sns.set_style("whitegrid")
sns.set_context("talk", font_scale=0.8)

# Set the figure size for 512x512 output
plt.figure(figsize=(8, 8))

# Create the heatmap with a diverging color palette
heatmap = sns.heatmap(
    corr_matrix,
    annot=True,          # Show the correlation values on the map
    fmt='.2f',           # Format annotations to two decimal places
    cmap='vlag',         # Use a diverging color map (good for correlations)
    linewidths=.5,       # Add lines between cells
    cbar_kws={"shrink": .8} # Shrink the color bar a bit
)

# Add a title and improve layout
plt.title('Customer Engagement Metrics Correlation Matrix', fontsize=18, pad=20)
plt.xticks(rotation=45, ha='right')
plt.yticks(rotation=0)

# --- 4. Save the Chart ---
# Ensure the layout is tight before saving
plt.tight_layout()
# Save the figure with a specific DPI to get 512x512 pixels
plt.savefig('chart.png', dpi=64)

print("Chart 'chart.png' generated successfully.")