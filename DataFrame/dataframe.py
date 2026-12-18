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