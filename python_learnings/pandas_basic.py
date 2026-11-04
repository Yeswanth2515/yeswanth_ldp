import pandas as pd
import numpy as np
import numpy as np

print("--- 1. Creating Series and DataFrames ---")
s = pd.Series([10, 20, 30, 40], index=['a', 'b', 'c', 'd'])
print("Series:\n", s)


s2=pd.Series({'a': "Yeswanth", 'b': "Rahul", 'c': "Anita", 'd': "Priya"})
print("\nSeries from dictionary:\n", s2)

data = {
    'Name': ['Yeswanth', 'Rahul', 'Anita', 'Priya'],
    'Age': [21, 22, 21, 23],
    'City': ['Vijayawada', 'Hyderabad', 'Chennai', 'Bangalore'],
    'Salary': [75000, 68000, 72000, 80000]
}
df = pd.DataFrame(data)
print("\nDataFrame:\n", df)


print("\n--- 2. DataFrame Inspection and Attributes ---")
print("Head (first 2 rows):\n", df.head(2))
print("\nTail (last 1 row):\n", df.tail(1))
print("\nShape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nData Types:\n", df.dtypes)
print("\nInfo Summary:")
df.info()
print("\nStatistical Summary:\n", df.describe())


print("\n--- 3. Selection, Indexing, and Filtering ---")
print("Selecting single column ('Name'):\n", df['Name'])
print("\nSelecting multiple columns:\n", df[['Name', 'Salary']])

print("\nUsing .loc (label-based indexing for row 0):\n", df.loc[0])
print("\nUsing .loc (label-based indexing for row 0,1 and age column):\n", df.loc[0:2, ['Age']])
print("\nUsing .iloc (integer-based indexing for rows 0 to 2):\n", df.iloc[0:2])
print("\nUsing .iloc (integer-based indexing for rows 0 to 2 and city column):\n", df.iloc[0:2, 2:3])


print("\nFiltering (Age > 21):\n", df[df['Age'] > 21])
print("\nFiltering multiple conditions (Age == 21 and City == 'Vijayawada'):\n", df[(df['Age'] == 21) & (df['City'] == 'Vijayawada')])


print("\n--- 4. Adding, Modifying, and Dropping Columns ---")
df['Bonus'] = df['Salary'] * 0.10
print("Added 'Bonus' column:\n", df)

df['Department'] = 'Engineering'
print("\nModified with scalar broadcast:\n", df)

df_dropped = df.drop(columns=['Bonus'])
print("\nDropped 'Bonus' column:\n", df_dropped)


print("\n--- 5. Handling Missing Data (NaN) ---")
df_nan = df.copy()
df_nan.loc[1, 'Salary'] = np.nan
df_nan.loc[2, 'City'] = np.nan
print("DataFrame with NaNs:\n", df_nan)

print("\nCheck missing values (isnull):\n", df_nan.isnull())
print("\nSum of missing values per column:\n", df_nan.isnull().sum())

print("\nFilling missing values (fillna):\n", df_nan.fillna({'Salary': df_nan['Salary'].mean(), 'City': 'Unknown'}))
print("\nDropping rows with any NaN (dropna):\n", df_nan.dropna())


print("\n--- 6. Groupby Operations ---")
sales_data = {
    'Department': ['IT', 'HR', 'IT', 'HR', 'Finance', 'Finance'],
    'Employee': ['Yeswanth', 'Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Salary': [75000, 50000, 80000, 52000, 90000, 95000]
}
sales_df = pd.DataFrame(sales_data)
print("\nSales DataFrame:\n", sales_df)

grouped = sales_df.groupby('Department')
print("\nAverage Salary by Department:\n", grouped['Salary'].mean())
print("\nSum and Max Salary by Department:\n", grouped['Salary'].agg(['sum', 'max']))


print("\n--- 7. Merging, Joining, and Concatenating ---")
df1 = pd.DataFrame({'EmpID': [1, 2, 3], 'Name': ['Yeswanth', 'Rahul', 'Anita']})
df2 = pd.DataFrame({'EmpID': [1, 2, 4], 'Project': ['Alpha', 'Beta', 'Gamma']})

merged_inner = pd.merge(df1, df2, on='EmpID', how='inner')
print("\nInner Merge:\n", merged_inner)

merged_outer = pd.merge(df1, df2, on='EmpID', how='outer')
print("\nOuter Merge:\n", merged_outer)

concatenated = pd.concat([df1, pd.DataFrame({'EmpID': [4], 'Name': ['Priya']})], ignore_index=True)
print("\nConcatenated DataFrames:\n", concatenated)


print("\n--- 8. Sorting and Ranking ---")
sorted_df = df.sort_values(by='Salary', ascending=False)
print("\nSorted by Salary (Descending):\n", sorted_df)


print("\n--- 9. Reading and Writing Files (CSV/Excel) ---")
output_file = "sample_output.csv"
df.to_csv(output_file, index=False)
print(f"\nDataFrame successfully written to {output_file}")

read_df = pd.read_csv(output_file)
print("\nSuccessfully read back from CSV:\n", read_df)

