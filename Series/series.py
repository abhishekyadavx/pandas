""" Pandas Series """
"""
A Series is a one-dimensional array-like object that can hold any data type, such as integers, strings, or floats. It is the fundamental 
building block of data in Pandas.

You can create a Series by passing a Python list to the pd.Series() constructor.
"""
"""
data = [...]: We first define a simple Python list of integers.
s = pd.Series(data): We call the Series constructor from the pd (Pandas) library, passing our list to it. This creates the Series object.
"""
import pandas as pd

# A python list of numbers
data = [10, 20, 30, 40, 50]

# Create a Pandas Series from the list
s = pd.Series(data)

# Print the Series
print(s)
"""
OUTPUT: The output will display your Series. Notice that it has two columns: the index on the left (0-4) and the values on the right 
(10-50). Pandas automatically creates a default integer index if one is not specified.
"""


""" Access Elements in the Series by Index """
"""
Access individual elements or a subset of elements from the Series you created. Accessing data is a fundamental operation in data analysis. 
You can access elements in a Series using their index, similar to how you would with a Python list.
"""

print("\nFirst Element:", s[0])

print("\nElements from 1 to 2:")
print(s[1:3])
"""
s[0]: This retrieves the value at index 0, which is 10.
s[1:3]: This is called slicing. It retrieves the elements starting from index 1 up to (but not including) index 3. This will give you the elements at index 1 and 2.
"""


""" Print the Series data types and shape """
"""
Inspect two important properties of a Series: its data type (dtype) and its shape. Understanding these attributes is crucial for debugging 
and data validation.

dtype: This attribute tells you the data type of the values stored in the Series (e.g., int64 for integers, float64 for floating-point 
numbers, object for strings).
shape: This attribute returns a tuple representing the dimensions of the Series. For a Series, which is 1-dimensional, it will be a tuple 
with a single value, (n,), where n is the number of elements.
"""

print("\nData type:", s.dtype)
print("\nShape:", s.shape)