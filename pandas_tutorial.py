import pandas as pd

# Load the dataset
df = pd.read_csv('telco_churn.csv')

# View the first 5 rows
print(df.head())

# View the shape (rows, columns)
print(df.shape)

# View column names
print(df.columns)

# View info about the dataset
print(df.info())

# View basic statistics
print(df.describe())

# Select a single column
print(df['State'])

# Select multiple columns
print(df[['State', 'Churn', 'Customer service calls']])

# Filter rows where Churn is True
print(df[df['Churn'] == True])

# Count how many customers churned
print(df['Churn'].value_counts())

# Sort by Account length
print(df.sort_values('Account length', ascending=False).head())

# Group by Churn and get mean values
print(df.groupby('Churn')['Customer service calls'].mean())

# Check for missing values
print(df.isnull().sum())

# Drop rows with missing values
df_clean = df.dropna()
print(df_clean.shape)

# Fill missing values with 0
df_filled = df.fillna(0)
print(df_filled.isnull().sum())

# Create a dataframe from a dictionary
data_dict = {'name': ['John', 'Jane', 'Jim'], 'age': [25, 30, 35]}
df2 = pd.DataFrame(data_dict)
print(df2)

# View bottom 5 rows
print(df.tail())

# Find unique values in a column
print(df['State'].unique())

# Filter rows using multiple conditions
print(df[(df['Churn'] == True) & (df['Customer service calls'] > 3)])

# Drop a specific column
df_dropped = df.drop(columns=['Area code'])
print(df_dropped.head())

# Create a new calculated column
df['Total charge'] = df['Total day charge'] + df['Total eve charge'] + df['Total night charge']
print(df[['Total day charge', 'Total eve charge', 'Total night charge', 'Total charge']].head())

# Update a column using apply and lambda
df['Churn'] = df['Churn'].apply(lambda x: 1 if x == True else 0)
print(df['Churn'].head())

# Output to a new CSV file
df.to_csv('output.csv', index=False)
print("Saved to output.csv!")

# Delete a dataframe
del df2
print("df2 deleted!")