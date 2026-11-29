# Reflection

#1) A boolean mask can be applied to a dataframe and allows you to select specific rows based on a condition. 
# This will display only the rows which satisfy the given statement.

#2) df["revenue"] selects the revenue column by itself. df[["revenue"]] selects the same column but keeps it as a 
# DataFrame. The difference is how pandas stores and handles the data.

#3) The most compelling reason to choose pandas over Excel is that you dont have to manually do most of the sorting 
# and organizing. You only have to write the steps once and can re-run them on future files. Also, you don't have to 
# worry about accidentally dragging a formula wrong and breaking your spreadsheet since every single change is saved in 
# your code.


import pandas as pd

df = pd.read_csv ('data/retail_sales.csv')

# Inspection Commands
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)


#Exercise 2
south = df[df['region']=='South']

print(len(south))
print(south.head())


#Exercise 3
top_5 = df.sort_values('revenue',
    ascending=False).head(5)

print(top_5)


#Exercise 4
big_south = df[(df['region'] == 'South') &
               (df['revenue'] > 1000)]

print(len(big_south))
print(big_south.head())


#Exercise 5
df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())

# Exercise 6

#Method 1
print(df['region'].unique())

#Method 2
print(df['region'].value_counts())

#Exercise 7
df_subset = df[['region', 'product', 'revenue']]
print(df_subset.shape)


#Exercise 8
df.to_csv('data/explored.csv',
          index=False)

