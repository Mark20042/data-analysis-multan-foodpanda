import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load the dataset
df = pd.read_csv(r'd:\FINALSQM\Foodpanda Analysis Dataset.csv')

# Filter for Multan city only
multan_df = df[df['city'] == 'Multan']

# Set up the figure style
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['font.family'] = 'Arial'
plt.rcParams['font.size'] = 10

# Create a figure with multiple subplots
fig = plt.figure(figsize=(16, 20))

# ==================== CHART 1: Restaurant Preferences by Age Group ====================
ax1 = fig.add_subplot(3, 2, 1)

restaurants = ['Subway', 'Pizza Hut', 'KFC', "McDonald's", 'Burger King']
age_groups = ['Teenager', 'Adult', 'Senior']
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']

x = np.arange(len(restaurants))
width = 0.25

for i, age in enumerate(age_groups):
    age_data = multan_df[multan_df['age'] == age]
    counts = [len(age_data[age_data['restaurant_name'] == r]) for r in restaurants]
    bars = ax1.bar(x + i*width, counts, width, label=age, color=colors[i], edgecolor='black', linewidth=0.5)
    # Add value labels on bars
    for bar, count in zip(bars, counts):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2, str(count), 
                ha='center', va='bottom', fontsize=8, fontweight='bold')

ax1.set_xlabel('Fast Food Chain', fontweight='bold')
ax1.set_ylabel('Number of Orders', fontweight='bold')
ax1.set_title('Restaurant Preferences by Age Group in Multan', fontweight='bold', fontsize=12)
ax1.set_xticks(x + width)
ax1.set_xticklabels(restaurants, rotation=15)
ax1.legend(title='Age Group')
ax1.set_ylim(0, 120)

# ==================== CHART 2: Overall Restaurant Popularity (Pie Chart) ====================
ax2 = fig.add_subplot(3, 2, 2)

overall_counts = multan_df['restaurant_name'].value_counts()
colors_pie = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
explode = (0.05, 0, 0, 0, 0)  # Explode the first slice

wedges, texts, autotexts = ax2.pie(overall_counts.values, labels=overall_counts.index, 
                                    autopct='%1.1f%%', colors=colors_pie, explode=explode,
                                    shadow=True, startangle=90)
ax2.set_title('Overall Restaurant Market Share in Multan', fontweight='bold', fontsize=12)

# ==================== CHART 3: Order Price Distribution by Age Group (Box Plot) ====================
ax3 = fig.add_subplot(3, 2, 3)

teen_prices = multan_df[multan_df['age'] == 'Teenager']['price']
adult_prices = multan_df[multan_df['age'] == 'Adult']['price']
senior_prices = multan_df[multan_df['age'] == 'Senior']['price']

bp = ax3.boxplot([teen_prices, adult_prices, senior_prices], 
                  labels=['Teenager', 'Adult', 'Senior'],
                  patch_artist=True)

for patch, color in zip(bp['boxes'], colors):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)

ax3.set_xlabel('Age Group', fontweight='bold')
ax3.set_ylabel('Order Price (PKR)', fontweight='bold')
ax3.set_title('Order Price Distribution by Age Group', fontweight='bold', fontsize=12)

# Add mean markers
means = [teen_prices.mean(), adult_prices.mean(), senior_prices.mean()]
ax3.scatter([1, 2, 3], means, color='red', marker='D', s=50, zorder=3, label='Mean')
ax3.legend()

# ==================== CHART 4: Average Order Price by Age Group (Bar Chart) ====================
ax4 = fig.add_subplot(3, 2, 4)

age_means = [teen_prices.mean(), adult_prices.mean(), senior_prices.mean()]
age_stds = [teen_prices.std(), adult_prices.std(), senior_prices.std()]

bars = ax4.bar(age_groups, age_means, color=colors, edgecolor='black', linewidth=1.5, yerr=age_stds, capsize=5)

# Add value labels
for bar, mean in zip(bars, age_means):
    ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50, f'PKR {mean:.0f}', 
            ha='center', va='bottom', fontweight='bold', fontsize=10)

ax4.set_xlabel('Age Group', fontweight='bold')
ax4.set_ylabel('Average Order Price (PKR)', fontweight='bold')
ax4.set_title('Average Order Price by Age Group (with Std Dev)', fontweight='bold', fontsize=12)
ax4.set_ylim(0, 1400)

# ==================== CHART 5: Top Restaurant by Age Group ====================
ax5 = fig.add_subplot(3, 2, 5)

# Data for preferred restaurants
preferred = {'Teenager': 'Subway', 'Adult': 'Subway', 'Senior': 'Pizza Hut'}
preferred_counts = [102, 87, 96]
preferred_pcts = [23.8, 22.4, 21.9]

bars = ax5.bar(age_groups, preferred_counts, color=colors, edgecolor='black', linewidth=1.5)

# Add restaurant names and percentages on bars
for i, (bar, name, pct) in enumerate(zip(bars, preferred.values(), preferred_pcts)):
    ax5.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2, 
            f'{name}\n({pct}%)', ha='center', va='bottom', fontweight='bold', fontsize=9)

ax5.set_xlabel('Age Group', fontweight='bold')
ax5.set_ylabel('Number of Orders', fontweight='bold')
ax5.set_title('Preferred Fast Food Chain by Age Group', fontweight='bold', fontsize=12)
ax5.set_ylim(0, 130)

# ==================== CHART 6: Age Group Distribution (Pie Chart) ====================
ax6 = fig.add_subplot(3, 2, 6)

age_counts = multan_df['age'].value_counts()
age_counts = age_counts.reindex(['Teenager', 'Adult', 'Senior'])

wedges, texts, autotexts = ax6.pie(age_counts.values, labels=age_counts.index, 
                                    autopct='%1.1f%%', colors=colors,
                                    shadow=True, startangle=90, explode=(0.02, 0.02, 0.02))
ax6.set_title('Order Distribution by Age Group in Multan', fontweight='bold', fontsize=12)

# Adjust layout and save
plt.tight_layout()
plt.savefig(r'd:\FINALSQM\Multan_Analysis_Charts.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.savefig(r'd:\FINALSQM\Multan_Analysis_Charts.pdf', dpi=300, bbox_inches='tight', facecolor='white')
print("Charts saved successfully!")
print("- Multan_Analysis_Charts.png")
print("- Multan_Analysis_Charts.pdf")

# Also create individual charts
# Chart 1: Restaurant by Age - Horizontal Stacked Bar
fig2, ax = plt.subplots(figsize=(12, 6))

# Prepare data for stacked bar
data_matrix = []
for age in age_groups:
    age_data = multan_df[multan_df['age'] == age]
    counts = [len(age_data[age_data['restaurant_name'] == r]) for r in restaurants]
    data_matrix.append(counts)

data_matrix = np.array(data_matrix)
bottom = np.zeros(3)

colors_stack = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']

for i, restaurant in enumerate(restaurants):
    ax.barh(age_groups, data_matrix[:, i], left=bottom, label=restaurant, color=colors_stack[i])
    bottom += data_matrix[:, i]

ax.set_xlabel('Number of Orders', fontweight='bold')
ax.set_ylabel('Age Group', fontweight='bold')
ax.set_title('Restaurant Preferences by Age Group (Stacked)', fontweight='bold', fontsize=14)
ax.legend(title='Restaurant', loc='lower right')

plt.tight_layout()
plt.savefig(r'd:\FINALSQM\Chart_Stacked_Bar.png', dpi=300, bbox_inches='tight', facecolor='white')
print("- Chart_Stacked_Bar.png")

# Chart 2: Summary Statistics Table as Image
fig3, ax = plt.subplots(figsize=(10, 4))
ax.axis('off')

table_data = [
    ['Age Group', 'N', 'Mean (PKR)', 'SD', 'Preferred Chain', 'Orders', '%'],
    ['Teenager', '429', '832.21', '406.83', 'Subway', '102', '23.8%'],
    ['Adult', '389', '776.46', '405.97', 'Subway', '87', '22.4%'],
    ['Senior', '438', '798.95', '403.37', 'Pizza Hut', '96', '21.9%'],
]

table = ax.table(cellText=table_data, loc='center', cellLoc='center',
                 colWidths=[0.15, 0.08, 0.12, 0.1, 0.15, 0.1, 0.1])
table.auto_set_font_size(False)
table.set_fontsize(11)
table.scale(1.2, 2)

# Style header row
for i in range(7):
    table[(0, i)].set_facecolor('#4ECDC4')
    table[(0, i)].set_text_props(fontweight='bold', color='white')

# Alternate row colors
for row in range(1, 4):
    for col in range(7):
        if row % 2 == 0:
            table[(row, col)].set_facecolor('#f0f0f0')

ax.set_title('Summary: Fast Food Preferences by Age in Multan', fontweight='bold', fontsize=14, pad=20)

plt.tight_layout()
plt.savefig(r'd:\FINALSQM\Summary_Table.png', dpi=300, bbox_inches='tight', facecolor='white')
print("- Summary_Table.png")

print("\n✓ All visualizations created successfully!")
