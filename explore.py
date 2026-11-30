# self-assessment questions
# 1. A True/False test for every row. It keeps the rows where the answer is True and throws away the ones that are False.
# 2. Single brackets give you a single column of numbers. Double brackets keep it as a mini-table. It matters when a function requires a table instead of a list.
# 3. You write the code once, and it handles massive amounts of new data instantly so you don't have to repeat manual work.
# EXCERCISE 1: Load It
import pandas as pd

df = pd.read_csv('data/retail_sales.csv')
print("DataFrame Basic Information:")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

print()

# EXCERCISE 2: Filter By Region

print("Filtered by Region: SOUTH")
south = df[df['region'] == 'South']
print(len(south))
print(south.head())

print()

# EXCERCISE 3: Top 5 By Revenue

print("Filtered by Revenue: TOP 5")
top_5 = df.sort_values('revenue', ascending=False).head(5)
print(top_5)

print()

# EXCERCISE 4: Two-Condition Filter

print("TWO CONDITION FILTER")
big_south = df[(df['region']=='South') & (df['revenue']>1000)]
print(len(big_south))
print(big_south.head())

print()

# EXCERCISE 5: A New Column

df['per_unit'] = df['revenue'] / df['quantity']
print("DataFrame with New Column:")
print(df.head())
print(df['per_unit'].mean())

print()

# EXCERCISE 6: Unique Values

print("Unique Values in 'region' Column:")
print(df['region'].unique())
print(df['region'].value_counts())

print()

# EXCERCISE 7: Select Columns

new_df = df[['region', 'product', 'revenue']]
print("New DataFrame with Selected Columns:")
print(new_df.shape)

print()

# EXCERCISE 8: Save

df.to_csv('data/explored.csv', index=False)

