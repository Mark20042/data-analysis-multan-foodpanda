import pandas as pd
from tabulate import tabulate

# Load the dataset
df = pd.read_csv(r'd:\FINALSQM\Foodpanda Analysis Dataset.csv')

# Filter for Multan city only
multan_df = df[(df['city'] == 'Multan')]

# Filter for Multan city only and Senior age group
senior_multan_df = df[(df['city'] == 'Multan') & (df['age'] == 'Senior')]

# Filter for Multan city only and Teenager age group
teenager_multan_df = df[(df['city'] == 'Multan') & (df['age'] == 'Teenager')]

# Filter for Multan city only and Adult age group
adult_multan_df = df[(df['city'] == 'Multan') & (df['age'] == 'Adult')]

# Calculate average order prices for each age group
teenager_avg_price = teenager_multan_df['price'].mean()
adult_avg_price = adult_multan_df['price'].mean()
senior_avg_price = senior_multan_df['price'].mean()

# Print the results
print("=" * 60)
print("AVERAGE ORDER PRICES BY AGE GROUP IN MULTAN")
print("=" * 60)
print(f"\n{'Age Group':<20} {'Avg Order Price':<20} {'Total Orders'}")
print("-" * 60)
print(f"{'Teenager':<20} Rs. {teenager_avg_price:,.2f}          {len(teenager_multan_df)}")
print(f"{'Adult':<20} Rs. {adult_avg_price:,.2f}          {len(adult_multan_df)}")
print(f"{'Senior':<20} Rs. {senior_avg_price:,.2f}          {len(senior_multan_df)}")
print("-" * 60)
print(f"{'Overall Multan':<20} Rs. {multan_df['price'].mean():,.2f}          {len(multan_df)}")
print("=" * 60)

# Create summary table
summary_data = [
    ['Teenager', f"Rs. {teenager_avg_price:,.2f}", len(teenager_multan_df)],
    ['Adult', f"Rs. {adult_avg_price:,.2f}", len(adult_multan_df)],
    ['Senior', f"Rs. {senior_avg_price:,.2f}", len(senior_multan_df)],
    ['Overall Multan', f"Rs. {multan_df['price'].mean():,.2f}", len(multan_df)]
]

summary_table = tabulate(summary_data, headers=['Age Group', 'Avg Order Price', 'Total Orders'], tablefmt='grid')

# Write to file
with open(r'd:\FINALSQM\averagedata.txt', 'w', encoding='utf-8') as f:
    f.write("AVERAGE ORDER PRICES BY AGE GROUP IN MULTAN\n")
    f.write("=" * 60 + "\n\n")
    f.write(summary_table)

print("\nData exported to averagedata.txt successfully!")