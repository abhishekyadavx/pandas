""" Pandas Data Cleaning """

"""
Data cleaning is a crucial first step in any data analysis or machine learning project. Real-world data is often messy, containing missing 
values, duplicate entries, or incorrect data types. Using raw, unclean data can lead to inaccurate analysis and unreliable conclusions.

Pandas is a powerful Python library that provides high-performance, easy-to-use data structures and data analysis tools. It is the go-to 
tool for data cleaning and manipulation in Python.
"""


""" ---------- Drop rows with dropna method ---------- """
"""
Handle missing data by dropping rows that contain null values. In Pandas, missing data is represented by NaN (Not a Number). One of the 
simplest strategies for dealing with NaN values is to remove the rows or columns that contain them.

The dropna() method allows you to do this easily. By default, it removes any row that contains at least one NaN value.
"""
import pandas as pd
import numpy as np

# Sample messy data
data = {
  'name': ['Alice', 'Bob', 'Charlie', 'David', 'Alice', 'Eva', 'Frank'],
  'age': [25, 30, 35, 40, 25, np.nan, 45],
  'city': ['New York', 'Los Angeles', 'New York', 'Chicago', 'New York', 'Boston', np.nan],
  'SALARY_IN_USD': ['50000', '60000', '70000', '80000', '50000', '90000', '100000']
}

# Create a DataFrame
df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)
print("\nOriginal DataFrame Info:")
df.info()

"""
This code will create a new DataFrame df_dropped with the NaN rows removed and print it. We are not modifying the original df yet, so we 
can explore other methods in the next steps.
"""
print("\nDataFrame after dropping rows with any missing values:")
df_dropped = df.dropna()
print(df_dropped)
"""
OUTPUT: The output will now include a new section showing the DataFrame after the rows with NaN values (rows for Eva and Frank) have been 
removed.
"""


""" ---------- Fill missing values using fillna ---------- """
"""
Another way to handle missing data: filling the missing values with a specific value using the fillna() method. Dropping rows with missing 
data can sometimes lead to significant data loss, especially if many rows have missing values. Filling them is often a better alternative.

You can fill NaN values with a constant, like 0 or "Unknown", or with a calculated value, like the mean or median of the column.
"""
"""
Instead of just printing the dropped DataFrame, we will now clean our main DataFrame df by filling the missing values. We will fill the 
missing age with the mean of the existing ages and the missing city with the string 'Unknown'.

We use *inplace=True* to modify the DataFrame 
directly.
"""
# Calculate the mean of the 'age' column
mean_age = df['age'].mean()

# Fill missing values using the recommended approach to avoid FutureWarnings
df.fillna({'age':mean_age, 'city':'Unkown'}, inplace=True)

print("\nDataFrame after filling missing values:")
print(df)
"""
The *inplace=True* argument modifies the DataFrame in place, meaning you don't need to assign the result back to a variable 
(e.g., df = df.fillna(...)).

NOTE: Note: The mean age is (25+30+35+40+25+45)/6 = 33.33.... Pandas will fill NaN with this value. The output above shows 35.0 for 
simplicity, your actual output for Eva's age will be the calculated mean.
"""


""" ---------- Drop duplicate rows with drop_duplicates ---------- """
"""
Remove duplicate rows from your DataFrame. Duplicate data can skew analysis and lead to incorrect results. The drop_duplicates() method 
helps identify and remove them.

In our original dataset, the row for 'Alice' appears twice with the exact same information. Now that we have handled missing values, our 
next cleaning task is to remove this duplicate entry.

By default, drop_duplicates() considers a row a duplicate if all of its column values are identical to another row's values.
"""
df.drop_duplicates(inplace=True)
print(df)


""" ---------- Rename columns using rename method ----------"""
"""
Consistent and clear column names are essential for code readability and maintainability. It's a common practice to use a consistent naming 
convention, such as all lowercase with underscores.

Our DataFrame has a column named SALARY_IN_USD. Let's rename it to a simpler, lowercase name: salary. The rename() method is perfect for 
this. You pass a dictionary to the columns argument where keys are the old names and values are the new names.
"""
df.rename(columns={'SALARY_IN_USD':'salary'}, inplace=True)
print(df)


""" ---------- Convert column types with astype ----------"""
"""
Convert the data type of a column. Correct data types are crucial for performing calculations and for memory efficiency.

If you look at the initial df.info() output, you'll notice the SALARY_IN_USD column had a Dtype of object, which means it was storing the 
numbers as strings. We cannot perform mathematical operations (like calculating the average salary) on strings. We need to convert this 
column to a numeric type, such as int (integer).

The astype() method is used for this purpose.
"""
df['salary'] = df['salary'].astype(int)

print("\nDataFrame after converting data types:")
print(df)

print("\nFinal DataFrame Info:")
df.info()
"""
With the salary column as an integer type, you can now perform calculations like df['salary'].mean().
"""

""" SUMMARY """
"""
Handling Missing Values: You saw how to remove rows with NaN using dropna() and how to fill them with meaningful data using fillna().
Removing Duplicates: You used drop_duplicates() to eliminate redundant rows from your dataset.
Renaming Columns: You learned to make column names more consistent and readable with the rename() method.
Converting Data Types: You used astype() to change a column's data type to the correct format, enabling further analysis.
"""