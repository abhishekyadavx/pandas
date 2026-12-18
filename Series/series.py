""" Create a simple Series from a list """

import pandas as pd


# A python list of numbers
data = [10, 20, 30, 40, 50]

# Create a Pandas Series from the list
s = pd.Series(data)

# Print the Series
print(s)


""" Access Elements in the Series by Index """

print("\nFirst Element:", s[0])

print("\nElements from 1 to 2:")
print(s[1:3])


""" Print the Series data types and shape """

print("\nData type:", s.dtype)
print("\nShape:", s.shape)
