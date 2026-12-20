""" Pandas DataFrame """

"""
A DataFrame is a two-dimensional, size-mutable, and potentially heterogeneous tabular data structure with labeled axes (rows and columns). 
It is one of the most commonly used data structures in modern data analysis.
"""


""" ---------- Create DataFrame from dictionary ---------- """
"""
Most common method for creating a Pandas DataFrame: from a Python dictionary. When you use a dictionary, the keys become the column names, and the values (which are typically lists or arrays) become the data in those columns.
"""
import pandas as pd

# Dictionary
students = {
  'Name':['Abhishek', 'Amit', 'Aakash'],
  'Score':[85, 92, 78]
}

# Create DataFrame from Dictionary
df = pd.DataFrame(students)

# Print the DataFrame
print(df)
"""
OUTPUT: You should see the following output, which shows your dictionary data neatly organized into a table with default row indexes 
starting from 0.
"""


""" ---------- Specify column names in DataFrame ---------- """
"""
Control the order of columns in your DataFrame. By default, Pandas may not preserve the order of keys from your dictionary. You can explicitly define the column order by passing a list of column names to the columns parameter.
"""
df = pd.DataFrame(students, columns=['Score', 'Name'])
print(df)
"""
OUTPUT: The output will now show the 'Score' column first, as you specified.
"""


""" ---------- Add Index labels to DataFrame ---------- """
""" 
Replace the default numeric index (0, 1, 2, ...) with more meaningful labels. This is done using the index parameter, which allows you to 
assign a custom index to each row.

Let's assign unique student IDs as the index for our DataFrame. 
"""
# Define custom index labels
index_labels = ['ID1', 'ID2', 'ID3']

# Create DataFrame with custom index
df = pd.DataFrame(students, index=index_labels)
print(df)
"""
OUTPUT: You will now see the default numeric index replaced by your custom 'ID' labels.
"""


""" ---------- Access DataFrame columns using dot notation ---------- """
"""
Convenient way to access a single column of a DataFrame: dot notation. If a column's name is a valid python identifier
(no spaces, doesn't start with a number, etc), you can access it as an attribute of the DataFrame object.

The output will be a Pandas Series, which is essentially a single column of a DataFrame.
"""
df = pd.DataFrame(students)

# Access and print the 'Name' column using dot notation
print(df.Name)



""" ---------- Display DataFrame info using .info() method ---------- """
"""
This is an essential method that provides a concise summary of DataFrame, including the data type of each column, the number of non-null 
values and memory usuage. It's great first step when exploring a new dataset.

The output gives you a detailed overview of your DataFrame's structure and content.

NOTE: .info() prints the summary directly, so you don't need to wrap it in a print() function.
"""
# Display a summary of the DataFrame
df.info()