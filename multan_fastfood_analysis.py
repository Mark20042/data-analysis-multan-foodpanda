import pandas as pd

# Load the dataset
df = pd.read_csv(r'd:\FINALSQM\Foodpanda Analysis Dataset.csv')

# Filter for Multan city only
multan_df = df[df['city'] == 'Multan']

output = []
output.append("=" * 70)
output.append("PREFERRED FAST FOOD CHAIN BY AGE DEMOGRAPHIC IN MULTAN")
output.append("Foodpanda Data Analysis")
output.append("=" * 70)

output.append(f"\nTotal Orders in Dataset: {len(df)}")
output.append(f"Total Orders in Multan: {len(multan_df)}")
output.append(f"\nAge Demographics in Multan: {list(multan_df['age'].unique())}")

output.append("\n" + "=" * 70)
output.append("ANALYSIS BY AGE DEMOGRAPHIC")
output.append("=" * 70)

age_groups = multan_df['age'].unique()
results = {}

for age in sorted(age_groups):
    age_data = multan_df[multan_df['age'] == age]
    total_orders = len(age_data)
    restaurant_counts = age_data['restaurant_name'].value_counts()
    top_restaurant = restaurant_counts.index[0]
    top_count = restaurant_counts.values[0]
    
    results[age] = {
        'total_orders': total_orders,
        'top_restaurant': top_restaurant,
        'top_count': top_count,
        'all_restaurants': restaurant_counts
    }
    
    output.append(f"\n{'=' * 50}")
    output.append(f"AGE GROUP: {age.upper()}")
    output.append(f"{'=' * 50}")
    output.append(f"Total Orders: {total_orders}")
    output.append(f"\nPreferred Fast Food Chain: {top_restaurant}")
    output.append(f"Number of Orders: {top_count} ({(top_count/total_orders*100):.1f}%)")
    output.append(f"\nAll Restaurant Rankings:")
    for i, (restaurant, count) in enumerate(restaurant_counts.items(), 1):
        percentage = (count / total_orders) * 100
        output.append(f"  {i}. {restaurant}: {count} orders ({percentage:.1f}%)")

output.append("\n" + "=" * 70)
output.append("SUMMARY: TOP FAST FOOD CHAIN BY AGE IN MULTAN")
output.append("=" * 70)
output.append(f"\n{'Age Demographic':<20} {'Preferred Chain':<20} {'Orders':<10} {'% of Group'}")
output.append("-" * 70)

for age in sorted(results.keys()):
    r = results[age]
    percentage = (r['top_count'] / r['total_orders']) * 100
    output.append(f"{age:<20} {r['top_restaurant']:<20} {r['top_count']:<10} {percentage:.1f}%")

output.append("\n" + "=" * 70)
output.append("OVERALL RESTAURANT POPULARITY IN MULTAN")
output.append("=" * 70)
overall_counts = multan_df['restaurant_name'].value_counts()
for i, (restaurant, count) in enumerate(overall_counts.items(), 1):
    percentage = (count / len(multan_df)) * 100
    output.append(f"  {i}. {restaurant}: {count} orders ({percentage:.1f}%)")

output.append("\n" + "=" * 70)
output.append("END OF ANALYSIS")
output.append("=" * 70)

# Write to file
result_text = "\n".join(output)
with open(r'd:\FINALSQM\multan_analysis_results.txt', 'w') as f:
    f.write(result_text)

print(result_text)
