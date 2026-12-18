""" Pandas DataFrame """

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
Specify column names in DataFrame
You can explicitly define the column order by passing list of column names to the column parameter
"""
df = pd.DataFrame(students, columns=['Score', 'Name'])
print(df)

""" Add Index labels to DataFrame """

# Define custom index labels
index_labels = ['ID1', 'ID2', 'ID3']

# Create DataFrame with custom index
df = pd.DataFrame(students, index=index_labels)
print(df)


""" Access DataFrame columns using dot notation """
"""
Convenient way to access a single column of a DataFrame: dot notation. If a column's name is a valid python identifier
(no spaces, doesn't start with a number, etc), you can access it as an attribute of the DataFrame object.

The output will be a Pandas Series, which is essentially a single column of a DataFrame.
"""
df = pd.DataFrame(students)

# Access and print the 'Name' column using dot notation
print(df.Name)


""" Display DataFrame info using .info() method """
"""
This is an essential method that provides a concise summary of DataFrame, including the data type of each column, the number of non-null 
values and memory usuage. It's great first step when exploring a new dataset.

The output gives you a detailed overview of your DataFrame's structure and content.

NOTE: .info() prints the summary directly, so you don't need to wrap it in a print() function.
"""
# Display a summary of the DataFrame
df.info()