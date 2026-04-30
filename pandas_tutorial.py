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