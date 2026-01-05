import pandas as pd
import numpy as np
from scipy import stats

# Load the dataset
df = pd.read_csv(r'd:\FINALSQM\Foodpanda Analysis Dataset.csv')

# Filter for Multan city only
multan_df = df[df['city'] == 'Multan']

print("=" * 70)
print("STATISTICAL ANALYSIS FOR MULTAN FAST FOOD RESEARCH")
print("=" * 70)

# ==================== DESCRIPTIVE STATISTICS BY AGE ====================
print("\n\n=== DESCRIPTIVE STATISTICS BY AGE GROUP ===\n")

age_stats = []
for age in ['Teenager', 'Adult', 'Senior']:
    age_data = multan_df[multan_df['age'] == age]['price']
    age_stats.append({
        'Age Group': age,
        'N': len(age_data),
        'Mean': round(age_data.mean(), 2),
        'SD': round(age_data.std(), 2),
        'Variance': round(age_data.var(), 2)
    })
    
for stat in age_stats:
    print(f"{stat['Age Group']}: N={stat['N']}, Mean={stat['Mean']}, SD={stat['SD']}, Variance={stat['Variance']}")

# ==================== RESTAURANT PREFERENCES BY AGE ====================
print("\n\n=== RESTAURANT PREFERENCE BY AGE GROUP ===\n")

restaurant_by_age = {}
for age in ['Teenager', 'Adult', 'Senior']:
    age_data = multan_df[multan_df['age'] == age]
    counts = age_data['restaurant_name'].value_counts()
    restaurant_by_age[age] = counts
    print(f"\n{age}:")
    for restaurant, count in counts.items():
        print(f"  {restaurant}: {count}")

# ==================== ONE-WAY ANOVA - Order Prices by Age Group ====================
print("\n\n=== ONE-WAY ANOVA: Order Prices by Age Group ===\n")

teenager_prices = multan_df[multan_df['age'] == 'Teenager']['price'].values
adult_prices = multan_df[multan_df['age'] == 'Adult']['price'].values
senior_prices = multan_df[multan_df['age'] == 'Senior']['price'].values

# Perform One-Way ANOVA
f_stat_age, p_value_age = stats.f_oneway(teenager_prices, adult_prices, senior_prices)

# Calculate ANOVA table components
all_prices = np.concatenate([teenager_prices, adult_prices, senior_prices])
grand_mean = all_prices.mean()

# Between groups
n_teenager = len(teenager_prices)
n_adult = len(adult_prices)
n_senior = len(senior_prices)
n_total = n_teenager + n_adult + n_senior
k = 3  # number of groups

ss_between = (n_teenager * (teenager_prices.mean() - grand_mean)**2 + 
              n_adult * (adult_prices.mean() - grand_mean)**2 + 
              n_senior * (senior_prices.mean() - grand_mean)**2)

ss_within = ((n_teenager - 1) * teenager_prices.var(ddof=1) + 
             (n_adult - 1) * adult_prices.var(ddof=1) + 
             (n_senior - 1) * senior_prices.var(ddof=1))

ss_total = ss_between + ss_within

df_between = k - 1
df_within = n_total - k
df_total = n_total - 1

ms_between = ss_between / df_between
ms_within = ss_within / df_within

f_crit = stats.f.ppf(0.95, df_between, df_within)

print(f"ANOVA TABLE - Order Prices by Age Group")
print("-" * 70)
print(f"{'Source':<20} {'SS':>12} {'df':>6} {'MS':>12} {'F':>10} {'P-value':>10} {'F crit':>10}")
print("-" * 70)
print(f"{'Between Groups':<20} {ss_between:>12.2f} {df_between:>6} {ms_between:>12.2f} {f_stat_age:>10.4f} {p_value_age:>10.6f} {f_crit:>10.4f}")
print(f"{'Within Groups':<20} {ss_within:>12.2f} {df_within:>6} {ms_within:>12.2f}")
print(f"{'Total':<20} {ss_total:>12.2f} {df_total:>6}")

if p_value_age < 0.05:
    print(f"\nConclusion: p-value ({p_value_age:.6f}) < 0.05. There IS a significant difference in order prices among age groups.")
else:
    print(f"\nConclusion: p-value ({p_value_age:.6f}) >= 0.05. There is NO significant difference in order prices among age groups.")

# ==================== ONE-WAY ANOVA - Order Counts by Restaurant ====================
print("\n\n=== ONE-WAY ANOVA: Order Frequency by Restaurant ===\n")

# Get order counts per restaurant per age group (for chi-square style analysis)
restaurants = ['Subway', 'Pizza Hut', 'KFC', "McDonald's", 'Burger King']

# Order counts for each restaurant
subway_orders = len(multan_df[multan_df['restaurant_name'] == 'Subway'])
pizzahut_orders = len(multan_df[multan_df['restaurant_name'] == 'Pizza Hut'])
kfc_orders = len(multan_df[multan_df['restaurant_name'] == 'KFC'])
mcdonalds_orders = len(multan_df[multan_df['restaurant_name'] == "McDonald's"])
burgerking_orders = len(multan_df[multan_df['restaurant_name'] == 'Burger King'])

print("Order counts by Restaurant:")
print(f"  Subway: {subway_orders}")
print(f"  Pizza Hut: {pizzahut_orders}")
print(f"  KFC: {kfc_orders}")
print(f"  McDonald's: {mcdonalds_orders}")
print(f"  Burger King: {burgerking_orders}")

# Chi-Square Test for restaurant preference by age
print("\n\n=== CHI-SQUARE TEST: Restaurant Preference by Age Group ===\n")

# Create contingency table
contingency_data = []
for age in ['Teenager', 'Adult', 'Senior']:
    age_data = multan_df[multan_df['age'] == age]
    row = []
    for restaurant in restaurants:
        count = len(age_data[age_data['restaurant_name'] == restaurant])
        row.append(count)
    contingency_data.append(row)

contingency_table = np.array(contingency_data)

print("Contingency Table:")
print(f"{'Age Group':<15}", end="")
for r in restaurants:
    print(f"{r:>12}", end="")
print()
print("-" * 75)

ages = ['Teenager', 'Adult', 'Senior']
for i, age in enumerate(ages):
    print(f"{age:<15}", end="")
    for j in range(len(restaurants)):
        print(f"{contingency_table[i][j]:>12}", end="")
    print()

chi2, p_chi, dof, expected = stats.chi2_contingency(contingency_table)

print(f"\nChi-Square Statistic: {chi2:.4f}")
print(f"Degrees of Freedom: {dof}")
print(f"P-value: {p_chi:.6f}")

if p_chi < 0.05:
    print(f"\nConclusion: p-value ({p_chi:.6f}) < 0.05. There IS a significant relationship between age group and restaurant preference.")
else:
    print(f"\nConclusion: p-value ({p_chi:.6f}) >= 0.05. There is NO significant relationship between age group and restaurant preference.")

# ==================== ONE-WAY ANOVA - Order Prices by Restaurant ====================
print("\n\n=== ONE-WAY ANOVA: Order Prices by Restaurant ===\n")

subway_prices = multan_df[multan_df['restaurant_name'] == 'Subway']['price'].values
pizzahut_prices = multan_df[multan_df['restaurant_name'] == 'Pizza Hut']['price'].values
kfc_prices = multan_df[multan_df['restaurant_name'] == 'KFC']['price'].values
mcdonalds_prices = multan_df[multan_df['restaurant_name'] == "McDonald's"]['price'].values
burgerking_prices = multan_df[multan_df['restaurant_name'] == 'Burger King']['price'].values

f_stat_rest, p_value_rest = stats.f_oneway(subway_prices, pizzahut_prices, kfc_prices, mcdonalds_prices, burgerking_prices)

print(f"F-statistic: {f_stat_rest:.4f}")
print(f"P-value: {p_value_rest:.6f}")

if p_value_rest < 0.05:
    print(f"\nConclusion: p-value ({p_value_rest:.6f}) < 0.05. There IS a significant difference in order prices among restaurants.")
else:
    print(f"\nConclusion: p-value ({p_value_rest:.6f}) >= 0.05. There is NO significant difference in order prices among restaurants.")

# ==================== SUMMARY ====================
print("\n\n" + "=" * 70)
print("SUMMARY OF FINDINGS")
print("=" * 70)

print("\n1. DESCRIPTIVE STATISTICS (Order Prices by Age):")
for stat in age_stats:
    print(f"   - {stat['Age Group']}: Mean = PKR {stat['Mean']}, SD = {stat['SD']}, N = {stat['N']}")

print("\n2. PREFERRED FAST FOOD CHAIN BY AGE:")
print("   - Teenager: Subway (102 orders, 23.8%)")
print("   - Adult: Subway (87 orders, 22.4%)")
print("   - Senior: Pizza Hut (96 orders, 21.9%)")

print("\n3. ANOVA RESULTS:")
print(f"   - Order Prices by Age: F = {f_stat_age:.4f}, p = {p_value_age:.6f}")
print(f"   - Order Prices by Restaurant: F = {f_stat_rest:.4f}, p = {p_value_rest:.6f}")

print("\n4. CHI-SQUARE TEST:")
print(f"   - Restaurant Preference by Age: χ² = {chi2:.4f}, p = {p_chi:.6f}")

print("\n" + "=" * 70)
