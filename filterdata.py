import pandas as pd
from tabulate import tabulate

# Load the dataset
df = pd.read_csv(r'd:\FINALSQM\Foodpanda Analysis Dataset.csv')

# Filter for Multan city only
multan_df = df[(df['city'] == 'Multan') ]

# Filter for Multan city only and Senior age group
senior_multan_df = df[(df['city'] == 'Multan') & (df['age'] == 'Senior')]


# Filter for Multan city only and Teenager age group
teenager_multan_df = df[(df['city'] == 'Multan') & (df['age'] == 'Teenager')]

# Filter for Multan city only and Adult age group
adult_multan_df = df[(df['city'] == 'Multan') & (df['age'] == 'Adult')]



# Create formatted table (Multan data only)
table = tabulate(adult_multan_df, headers='keys', tablefmt='grid', showindex=False)



# Write to file
with open(r'd:\FINALSQM\filterdata.txt', 'w', encoding='utf-8') as f:
    f.write(table)

print("Multan data exported to filterdata.txt successfully!")
print(f"Total rows in Multan: {len(adult_multan_df)}")