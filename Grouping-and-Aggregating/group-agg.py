""" Pandas Grouping and Aggregating """

"""
Grouping and aggregating data are fundamental operations in data analysis. They allow you to split a large dataset into smaller groups 
based on certain criteria and then compute summary statistics for each group. This process is essential for uncovering patterns, comparing 
segments, and deriving meaningful insights from raw data.
"""

""" ---------- Group by single column using groupby ---------- """
"""
The basic usage of the groupby() method to split a DataFrame into groups. The groupby() method itself doesn't compute anything but returns 
a DataFrameGroupBy object. This object holds all the information needed to then apply calculations to each group.

First, let's group our sample DataFrame by the Category column. This will create distinct groups for 'Electronics', 'Clothing', and 'Books'.
"""
import pandas as pd

# Create a sample DataFrame representing product sales
data = {
  'Category': ['Electronics', 'Clothing', 'Electronics', 'Books', 'Clothing', 'Books'],
  'Region': ['North', 'South', 'North', 'West', 'East', 'West'],
  'Sales': [1200, 800, 1500, 300, 900, 450],
  'Units': [10, 25, 8, 15, 20, 18]
}
df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)
print("\n" + "="*35 + "\n")

# Group by the 'Category' column
grouped_by_category = df.groupby('Category')

# The result is a DataFrameGroupBy object
print("Type of the grouped object:")
print(type(grouped_by_category))

# To see the contents, you can iterate over the groups
print("\nIterating over groups to see their content:")
for name, group in grouped_by_category:
  print(f"\nGroup: {name}")
  print(group)
"""
OUTPUT: You will see the original DataFrame, followed by the type of the groupby object, and then the content of each group. This 
demonstrates that the DataFrame has been successfully split based on the unique values in the 'Category' column.
"""


""" ---------- Apply sum aggregation on groups ---------- """
"""
Apply an aggregation function to the groups you've created. After grouping the data, the most common next step is to perform a calculation, 
such as sum(), mean(), count(), or max(), on each group.

Let's calculate the total sales for each product category. To do this, you first group by Category and then select the Sales column to 
apply the sum() function.
"""
# Group by 'Category' and calculate the sum of 'Sales' for each group
category_sales_sum = df.groupby('Category')['Sales'].sum()
print("\nTotal sales per category:")
print(category_sales_sum)
"""
OUTPUT: The output will now show a Pandas Series where the index is the category name and the values are the total sales for that category.

This is a powerful and concise way to summarize your data. You can apply the same logic to other numeric columns or use other aggregation 
functions like mean() to find the average.
"""


""" ---------- Aggregate multiple functions with agg ---------- """
"""
Apply multiple aggregation functions to your groups simultaneously using the agg() method. This is very useful when you want to compute 
several summary statistics at once, such as both the total and the average sales.

The agg() method can be passed a list of strings, where each string is the name of an aggregation function. Let's calculate both the sum 
and mean of Sales for each Category.
"""
# Group by 'Category' and apply multiple aggregations on 'Sales'
category_agg = df.groupby('Category')['Sales'].agg(['sum', 'mean'])

print("\nSum and mean of sales per category:")
print(category_agg)
"""
OUTPUT: The output is now a DataFrame. The index is still the Category, but the columns are hierarchical, showing both sum and mean for the 
Sales data.

The agg() method provides a flexible way to generate comprehensive summaries of your grouped data.
"""


""" ---------- Group by multiple columns ---------- """
"""
Group a DataFrame by more than one column. This is useful for creating more granular groups and analyzing interactions between different 
categories. To do this, you simply pass a list of column names to the groupby() method.

Let's find the total sales for each combination of Region and Category. This will show us how sales of different product categories are 
distributed across regions.
"""
# Group by multiple columns: 'Region' and 'Category'
multi_group_sum = df.groupby(['Region', 'Category'])['Sales'].sum()

print("\nTotal sales per Region and Category:")
print(multi_group_sum)
"""
OUTPUT: The output will have a MultiIndex on the rows, with the first level being Region and the second level being Category. This provides 
a detailed breakdown of sales.

As you can see, grouping by multiple columns allows for a deeper and more hierarchical analysis of your dataset.
"""


""" ---------- Reset index on grouped DataFrame ---------- """
"""
Convert the grouped output back into a regular DataFrame, where the grouping keys are columns instead of the index. By default, groupby() 
makes the grouping keys the index of the resulting Series or DataFrame. Sometimes, you want a "flat" DataFrame for further processing or 
visualization.

The easiest way to achieve this is by using the as_index=False parameter within the groupby() method.

Let's repeat the single-column grouping from Step 2, but this time we'll keep Category as a regular column.
"""
# Group by 'Category' and aggregate, but keep 'Category' as a column
category_sales_flat = df.groupby('Category', as_index=False)['Sales'].sum()

print("\nGrouped data with 'Category' as a column:")
print(category_sales_flat)
print(type(category_sales_flat))
"""
OUTPUT: Observe the output. Instead of Category being the index, it is now the first column of a new DataFrame, and the DataFrame has a 
standard integer index (0, 1, 2).

This format is often more convenient for subsequent data manipulation tasks. An alternative method is to call .reset_index() on the grouped 
result, which achieves the same outcome.
"""


""" SUMMARY """
"""
Splitting a DataFrame into groups using df.groupby('column_name').
Applying a single aggregation function like .sum() to the groups.
Using the .agg() method to apply multiple aggregation functions at once.
Grouping by multiple columns to create a hierarchical summary using df.groupby(['col1', 'col2']).
Creating a flat DataFrame from a groupby operation by using the as_index=False parameter.
"""