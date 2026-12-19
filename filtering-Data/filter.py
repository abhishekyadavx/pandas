""" Pandas Filtering Data """

"""
Data filtering is one of the most common and essential tasks in data analysis. It allows you to select a subset of your data that meets specific criteria, enabling you to focus on the information that is most relevant to your analysis.

Pandas is a powerful Python library for data manipulation and analysis. Its core data structure, the DataFrame, is a two-dimensional table of data with rows and columns. In this lab, you will learn several fundamental techniques to filter rows from a Pandas DataFrame.
"""

""" Filter rows with boolean condition """
""" 
Most basic filtering technique: boolean indexing. This method involves creating a boolean condition that returns a Pandas Series of True 
and False values. When you pass this Series to a DataFrame, it returns only the rows where the value is True.
"""

# Let's start by filtering our DataFrame to find all employees who are older than 30.
import pandas as pd
import numpy as np

# Create a sample DataFrame
data = {
  'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank'],
  'Department': ['HR', 'HR', 'Sales', 'IT', 'IT', 'Finance'],
  'Age': [25, 45, 38, 52, 29, 33],
  'Salary': [50000, 80000, 75000, 95000, 62000, np.nan]
}

df = pd.DataFrame(data)

# Filter for employees older than 30
# older_than_30 = df[df['Age'] > 30]

# print("Employees older than 30:")
# print(older_than_30)

""" Combine filters using & operator """
"""
Combine multiple conditions to perform more complex filtering. You can combine boolean conditions using logical operators. The most common ones are & for AND and | for OR.

A crucial syntax rule is that each condition must be enclosed in parentheses () due to Python's operator precedence.
"""
# Filter for employees in IT and older than 30.
# it_and_older = df[(df['Department'] == 'IT') & (df['Age'] > 30)]

# print("IT employees older than 30:")
# print(it_and_older)

""" Use isin method for value matching """
"""
Filter for rows where a column's value is one of several possible values. While you could use multiple | (OR) conditions, a more efficient 
and readable way is to use the isin() method. This method takes a list of values and returns True for each row where the column's value is 
in that list.
"""
# Filter for employees in HR or Finance departments
# hr_or_finance = df[(df['Department'] == 'HR') | (df['Department'] == 'Finance')]
# hr_or_finance = df[df['Department'].isin(['HR', 'Finance'])]

# print("Employees in HR or Finance:")
# print(hr_or_finance)
"""
Here, isin(['HR', 'Finance']) checks which rows in the Department column have a value of either 'HR' or 'Finance'.
"""

""" Filter with notnull to remove NaN """
"""
In Pandas, missing values are typically represented by NaN (Not a Number). It's often necessary to filter out rows that 
contain these missing values before performing calculations.

The .notnull() method returns a boolean Series that is True for non-missing values and False for missing (NaN) values. You can 
use this to easily remove rows with NaN in a specific column.
"""
# Filter out rows with missing Salary
# valid_salary = df[df['Salary'].notnull()]

# print(valid_salary)

""" Count filtered rows using len function """
"""
Count the number of rows in a filtered DataFrame. After applying a filter, you often need to know how many rows matched your criteria. A simple way to do this is by using Python's built-in len() function, which returns the number of rows in a DataFrame.
"""
# Filter for employees in the IT department
it_employees = df[df['Department'] == 'IT']

# Count the number of IT employees
num_it_employees = len(it_employees)

print(f"Number of employees in IT: {num_it_employees}")
print(it_employees.shape)