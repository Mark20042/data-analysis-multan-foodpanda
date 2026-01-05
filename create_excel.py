import pandas as pd
import os
from scipy import stats

# Define file paths
csv_path = r'd:\FINALSQM\Foodpanda Analysis Dataset.csv'
excel_output_path = r'd:\FINALSQM\Foodpanda_Analysis_Report.xlsx'

print("Loading dataset...")
# Load the dataset
try:
    df = pd.read_csv(csv_path)
    print(f"Dataset loaded successfully: {len(df)} rows")
except FileNotFoundError:
    print(f"Error: CSV file not found at {csv_path}")
    exit()

# Filter for Multan city only
multan_df = df[df['city'] == 'Multan']
print(f"Filtered Multan data: {len(multan_df)} rows")

# Write to Excel with multiple sheets
print(f"Writing to Excel file: {excel_output_path}")
try:
    with pd.ExcelWriter(excel_output_path, engine='openpyxl') as writer:
        # Sheet 1: All Data
        df.to_excel(writer, sheet_name='All Data', index=False)
        print("- 'All Data' sheet created")
        
        # Sheet 2: Multan Only
        multan_df.to_excel(writer, sheet_name='Multan Only', index=False)
        print("- 'Multan Only' sheet created")

        # Sheet 3: Multan Teenager
        teenager_df = multan_df[multan_df['age'] == 'Teenager']
        teenager_df.to_excel(writer, sheet_name='Multan Teenager', index=False)
        print(f"- 'Multan Teenager' sheet created ({len(teenager_df)} rows)")

        # Sheet 4: Multan Adult
        adult_df = multan_df[multan_df['age'] == 'Adult']
        adult_df.to_excel(writer, sheet_name='Multan Adult', index=False)
        print(f"- 'Multan Adult' sheet created ({len(adult_df)} rows)")

        # Sheet 5: Multan Senior
        senior_df = multan_df[multan_df['age'] == 'Senior']
        senior_df.to_excel(writer, sheet_name='Multan Senior', index=False)
        print(f"- 'Multan Senior' sheet created ({len(senior_df)} rows)")

        # Sheet 6: Price Analysis & ANOVA
        # Calculate averages
        teenager_avg = teenager_df['price'].mean()
        adult_avg = adult_df['price'].mean()
        senior_avg = senior_df['price'].mean()
        
        # Perform ANOVA Test (One-way)
        # H0: No significant difference in mean prices among groups
        # H1: At least one group mean is different
        f_statistic, p_value = stats.f_oneway(teenager_df['price'], adult_df['price'], senior_df['price'])
        
        significance = "Significant difference found (p < 0.05)" if p_value < 0.05 else "No significant difference found (p >= 0.05)"

        anova_data = {
            'Metric': [
                'Teenager Average Price', 
                'Adult Average Price', 
                'Senior Average Price', 
                'Global Average (Multan)',
                '',
                'ANOVA F-Statistic',
                'ANOVA P-Value',
                'Conclusion'
            ],
            'Value': [
                teenager_avg,
                adult_avg,
                senior_avg,
                multan_df['price'].mean(),
                '',
                f_statistic,
                p_value,
                significance
            ],
            'Notes': [
                f'Orders: {len(teenager_df)}',
                f'Orders: {len(adult_df)}',
                f'Orders: {len(senior_df)}',
                f'Total: {len(multan_df)}',
                '',
                'Measure of variance between group means',
                'Probability of observing these results if H0 is true',
                'Is the price difference meaningful?'
            ]
        }
        
        anova_df = pd.DataFrame(anova_data)
        anova_df.to_excel(writer, sheet_name='Price Significance', index=False)
        print(f"- 'Price Significance' sheet created (ANOVA p-value: {p_value:.4f})")

        # Sheet 7: Restaurant Analysis (Chi-Square)
        # Create Contingency Table
        contingency_table = pd.crosstab(multan_df['age'], multan_df['restaurant_name'])
        
        # Perform Chi-Square Test of Independence
        # H0: Age and Restaurant preference are independent
        # H1: Age and Restaurant preference are dependent (related)
        chi2, p_value_chi2, dof, expected = stats.chi2_contingency(contingency_table)
        
        significance_chi2 = "Significant relationship found (p < 0.05)" if p_value_chi2 < 0.05 else "No significant relationship found (p >= 0.05)"

        # Prepare summary data for the sheet
        chi2_summary_data = {
            'Metric': [
                'Chi-Square Statistic',
                'P-Value',
                'Degrees of Freedom',
                'Conclusion'
            ],
            'Value': [
                chi2,
                p_value_chi2,
                dof,
                significance_chi2
            ]
        }
        chi2_summary_df = pd.DataFrame(chi2_summary_data)

        # Write Contingency Table first
        contingency_table.to_excel(writer, sheet_name='Restaurant Preference', startrow=0, startcol=0)
        
        # Write Stats below the table (leaving some space)
        chi2_summary_df.to_excel(writer, sheet_name='Restaurant Preference', startrow=len(contingency_table) + 3, startcol=0, index=False)
        
        print(f"- 'Restaurant Preference' sheet created (Chi-Square p-value: {p_value_chi2:.4f})")

        # Sheet 8: Preference Details (Counts & Percentages)
        # Create a detailed pivot table with counts
        pref_pivot = pd.crosstab(
            index=multan_df['restaurant_name'], 
            columns=multan_df['age'], 
            margins=True, 
            margins_name='Total'
        )
        
        # Calculate percentages per age group
        pref_pct = pd.crosstab(
            index=multan_df['restaurant_name'], 
            columns=multan_df['age'], 
            normalize='columns'
        ).mul(100).round(2)
        
        # Renaissance the column names for percentages
        pref_pct.columns = [f"{col} %" for col in pref_pct.columns]
        
        # Combine Count and Percentage
        # This joins the two dataframes side-by-side
        detailed_pref = pd.concat([pref_pivot, pref_pct], axis=1)
        
        # Sort by Total orders descending to see most popular at top
        detailed_pref = detailed_pref.sort_values(by='Total', ascending=False)
        
        detailed_pref.to_excel(writer, sheet_name='Preference Details')
        print(f"- 'Preference Details' sheet created")
        
    print("\nSuccess! Excel file created successfully.")
except ImportError:
    print("\nError: 'openpyxl' library is missing. Please run: pip install openpyxl")
except PermissionError:
    print(f"\nError: Permission denied. Please close '{os.path.basename(excel_output_path)}' if it is open.")
except Exception as e:
    print(f"\nAn unexpected error occurred: {e}")
