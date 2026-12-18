"""
Pandas is a powerful library for data manipulation and analysis in Python. One of the most fundamental tasks in data analysis is selecting 
specific subsets of your data. Whether you need to examine a single column, a few specific rows, or a complex slice of your dataset, Pandas 
provides a variety of flexible and efficient methods to get the job done.
"""
""" Select single column using bracket notation """
"""
Most common way to select a single column from a Pandas DataFrame. This is done using bracket notation [], similar to how you would access a value in a Python dictionary.

First, we need to load our data from the students.csv file into a DataFrame. Then, we can select a column by passing its name as a string inside the brackets.
"""
import pandas as pd

# df = pd.read_csv('students.csv')
# name_column = df['name']
# You will see the output, which is a Pandas Series object containing all the names from the 'name' column.
# Selecting a single column returns a Series, which is essentially a one-dimensional labeled array.
# print(name_column)


""" Select multiple columns by list """
"""
we will expand on the previous technique to select multiple columns at once. To do this, instead of passing a single string, you pass a list of column names inside the selection brackets. Notice the use of double brackets [[]]: the outer brackets are for the selection itself, and the inner brackets create the list of columns.
"""
# Load the CSV file into a DataFrame
df = pd.read_csv('students.csv')

# Select the 'name' and 'score' columns
subset = df[['name', 'score']]

# Print the resulting subset DataFrame
print(subset)
""" 
OUTPUT: The output will be a new DataFrame containing only the columns you specified.
Unlike selecting a single column which returns a Series, selecting multiple columns returns a new DataFrame.
"""


""" Use loc to select rows by label """
"""
Select data based on its label using the .loc accessor. The .loc indexer is primarily label-based, meaning you use the index names (or labels) to make selections. By default, when you load a CSV without specifying an index column, Pandas assigns a default integer index starting from 0. These integers act as the labels for the rows.
"""
# Load the CSV file into a DataFrame
df = pd.read_csv('students.csv')

# Select the row with index label 2
charlie_data = df.loc[2]

# Print the selected row
print(charlie_data)
"""
OUTPUT: The output will be a Series containing all the data for the row with index label 2.
This shows the data for the student "Charlie". Using .loc is a powerful way to access rows when you know their labels.
"""


""" Use iloc to select rows by integer position """
"""
Explore another selection method: .iloc. The .iloc indexer is primarily integer-position based. It works just like Python list slicing, where you use integer indices to access elements. This is different from .loc, which uses labels. While our default index labels are also integers, the distinction becomes crucial when you have non-integer labels.
"""
# Load the CSV file into a DataFrame
df = pd.read_csv('students.csv')

# Select the first row (at integer position 0)
first_row = df.iloc[0]

# Print the selected row
print(first_row)
"""
OUTPUT: The output will be a Series containing the data for the first student, "Alice".
Remember the key difference: .loc is for labels, .iloc is for integer positions.
"""


""" Slice rows and columns with loc """
"""
Combine what you've learned to perform more powerful selections. Both .loc and .iloc can select rows and columns simultaneously using the syntax df.loc[row_selector, column_selector].

We will use .loc to select a slice of rows and a slice of columns. A key feature of .loc is that when you slice with labels (e.g., 1:3), the end label (3) is inclusive.
"""
# Load the CSV file into a DataFrame
df = pd.read_csv('students.csv')

# Select rows with index labels 1 through 3 (inclusive)
# and columns from 'name' to 'major' (inclusive)
data_slice = df.loc[1:3, 'name':'major']

# Print the resulting slice
print(data_slice)
"""
OUTPUT: The output is a new DataFrame that is a specific "slice" of the original data.
This technique is extremely useful for isolating specific regions of your dataset for analysis.
"""