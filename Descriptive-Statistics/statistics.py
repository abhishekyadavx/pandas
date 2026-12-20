""" Pandas Descriptive Statistics """

"""
Descriptive statistics are fundamental to data analysis, providing simple summaries about the sample and the measures. With Pandas, a 
powerful data manipulation library in Python, calculating these statistics is straightforward and efficient.
"""


""" ---------- Compute mean using mean method ---------- """
"""
Calculate the mean (average) of a numerical column in a Pandas DataFrame. The mean is the sum of the values divided by the number of 
values, and it's one of the most common measures of central tendency.

Pandas provides the .mean() method, which can be called on a Series (a column of a DataFrame) to compute its mean.
"""
import pandas as pd

# Create a DataFrame
data = {
  'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
  'age': [24, 27, 22, 32, 29],
  'score': [85, 90, 78, 95, 88],
  'grade': ['B', 'A', 'C', 'A', 'B']
}
df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)
print("\n" + "="*30 + "\n")

# Calculate the mean of the 'score' column
score_mean = df['score'].mean()
print(f"Mean Score: {score_mean}")


""" ---------- Calculate median with median method ---------- """
"""
Calculate the median of a numerical column. The median is the middle value of a dataset that has been sorted in ascending order. It is 
often a better measure of central tendency than the mean when the data contains outliers.

Pandas makes this easy with the .median() method.
"""
# Calculate the median of the 'score' column
score_median = df['score'].median()
print(f"Median Score: {score_median}")


""" ---------- Find min and max values ---------- """
"""
Find the minimum and maximum values in a column. These statistics are useful for understanding the range and distribution of your data. 
Pandas provides the .min() and .max() methods for this purpose.
"""
# Find the minimum and maximum scores
score_min = df['score'].min()
score_max = df['score'].max()
print(f"Minimum Score: {score_min}")
print(f"Maximum Score: {score_max}")


""" ---------- Generate summary stats with describe ---------- """
"""
Use the powerful .describe() method. This single method generates a comprehensive summary of descriptive statistics for all numerical 
columns in your DataFrame, including count, mean, standard deviation, min, max, and quartile values.
"""
# Generate a summary of descriptive statistics
summary_stats = df.describe()
print("Descriptive Statistics Summary:")
print(summary_stats)
"""
OUTPUT: You will see a well-formatted table containing the summary statistics for the age and score columns.
"""


""" ---------- Count unique values with value_counts ---------- """
"""
Count the occurrences of unique values in a column, which is particularly useful for categorical data. The .value_counts() method returns a 
Series containing counts of unique values.
"""
# Count the occurrences of each grade
grade_counts = df['grade'].value_counts()
print("Grade Counts:")
print(grade_counts)


""" SUMMARY """
"""
.mean() to calculate the average.
.median() to find the central value.
.min() and .max() to determine the range of data.
.describe() to get a quick and comprehensive statistical summary.
.value_counts() to count unique values in a categorical column.
"""