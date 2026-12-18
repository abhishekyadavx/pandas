""" Pandas Reading External Data """

""" Read CSV files using read_csv() """
"""
Basic usage of the pd.read_csv() function to load data from a CSV file into a Pandas DataFrame.
"""
import pandas as pd

# Read the CSV file, treating lines starting with '#' as comments.
df = pd.read_csv('data.csv', comment='#')
print(df)


""" Specify header row in read_csv() """
"""
By default, read_csv() assumes that the first non-commented, non-skipped row in your file is the header row containing column names.

The header parameter allows you to explicitly specify which row to use as the header.
It takes an interger representing the row index(starting from 0).
"""

df = pd.read_csv('data.csv', comment='#', header=0)   # This practice is useful for code clarity and robustness.
print(df)


""" Handle missing values with na_values parameter """
"""
Handle custom representation of missing data.

Pandas automatically recognizes some common missing value indicators like empty strings, NA, or N/A, but not custom ones like "Not 
Available". We can use the na_values parameter to provide a list of strings that should be interpreted as NaN (Not a Number), which is 
Pandas' standard marker for missing data.
"""
missing_values = ['Not Available', 'N/A']

df = pd.read_csv('data.csv', comment='#', na_values=missing_values)
print(df)


""" Display first row using .head() method """
"""
When working with large datasets, printing the entire DataFrame is inefficient and can clutter your screen. The .head() method is a 
convenient way to get a quick preview of your data. By default, it returns the first 5 rows.

You can also pass an integer to .head() to specify the number of rows you want to see.
"""
df = pd.read_csv('data.csv', comment='#')
print(df.head(3))


""" Check DataFrame shape using shape attribute"""
"""
Check the dimensions of your DataFrame.

Knowing the number of rows and columns is a fundamental check in data analysis. Pandas DataFrames have a .shape attribute that returns a tuple containing the number of rows and columns.

NOTE: .shape is an attribute, not a method, so you don't use parentheses () when accessing it.
"""
df = pd.read_csv('data.csv', comment='#')
print(df.shape)