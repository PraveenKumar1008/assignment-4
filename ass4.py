#1. Create a 1D NumPy array of 20 random integers between 1 and 100. Find the minimum, maximum, mean, and standard deviation without using Python built-in functions — use only NumPy aggregation functions. 

import numpy as np

arr = np.random.randint(1, 101, 20)

print("Array:")
print(arr)
minimum = np.min(arr)# Find minimum value
maximum = np.max(arr)# Find maximum value
average = np.mean(arr)# Find mean
std_dev = np.std(arr)# Find standard deviation

print("Minimum =", minimum)
print("Maximum =", maximum)
print("Mean =", average)
print("Standard Deviation =", std_dev)


#answer of 2 
import numpy as np

# Create a 4x4 matrix
matrix = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]
])

print("Original Matrix:")
print(matrix)

# Extract diagonal elements
diagonal = np.diag(matrix)

print("\nDiagonal Elements:")
print(diagonal)

# Replace all even numbers with 0
matrix[matrix % 2 == 0] = 0

print("\nMatrix after replacing even numbers with 0:")
print(matrix)

# Find index of maximum value
max_index = np.argmax(matrix)

print("\nIndex of Maximum Value:")
print(max_index)



#answer of 3 
 import numpy as np

# Create first 3x3 array
A = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

# Create second 3x3 array
B = np.array([
    [9, 8, 7],
    [6, 5, 4],
    [3, 2, 1]
])

print("First Matrix (A):")
print(A)

print("\nSecond Matrix (B):")
print(B)

# Element-wise Addition
addition = A + B

print("\nAddition of A and B:")
print(addition)

# Element-wise Subtraction
subtraction = A - B

print("\nSubtraction of A and B:")
print(subtraction)

# Matrix Multiplication
multiplication = np.matmul(A, B)

print("\nMatrix Multiplication of A and B:")
print(multiplication)



#answer of 4
import numpy as np

# Create an array using linspace
arr1 = np.linspace(1, 5, 5)

# Create an array of zeros
arr2 = np.zeros(5)

# Create an array of ones
arr3 = np.ones(5)

print("Array 1 (linspace):")
print(arr1)

print("\nArray 2 (zeros):")
print(arr2)

print("\nArray 3 (ones):")
print(arr3)

# Stack arrays vertically
stacked_array = np.vstack((arr1, arr2, arr3))

print("\nFinal Stacked Array:")
print(stacked_array)


#anser of 5
import pandas as pd

# Create a DataFrame
data = {
    "Name": ["Aman", "Rohit", "Priya", "Neha", "Karan",
             "Pooja", "Rahul", "Ankit", "Simran", "Vikas"],
    
    "Age": [18, 19, 18, 20, 19, 18, 21, 20, 19, 18],
    
    "Marks": [85, 72, 90, 68, 77, 95, 80, 70, 88, 76],
    
    "City": ["Delhi", "Mumbai", "Jaipur", "Pune", "Kota",
             "Delhi", "Mumbai", "Jaipur", "Pune", "Kota"]
}

students = pd.DataFrame(data)

# Display the DataFrame
print("Student Data:")
print(students)

# First 5 rows
print("\nFirst 5 Rows:")
print(students.head())

# Basic statistics
print("\nBasic Statistics:")
print(students.describe())

# Students with marks greater than 75
print("\nStudents Scoring More Than 75 Marks:")
print(students[students["Marks"] > 75])

# Sort by marks in descending order
print("\nStudents Sorted by Marks (Descending):")
print(students.sort_values(by="Marks", ascending=False))




#answer of 6
import pandas as pd
import numpy as np

# Create a DataFrame with some missing values
data = {
    "Name": ["Aman", "Rohit", "Priya", "Neha", "Karan"],
    "Marks": [85, np.nan, 90, 70, np.nan],
    "City": ["Delhi", "Mumbai", np.nan, "Jaipur", np.nan]
}

students = pd.DataFrame(data)

print("Original DataFrame:")
print(students)

# Identify missing values
print("\nMissing Values:")
print(students.isnull())

# Fill missing marks with the mean
mean_marks = students["Marks"].mean()
students["Marks"] = students["Marks"].fillna(mean_marks)

print("\nDataFrame after filling missing Marks:")
print(students)

# Drop rows where City is missing
students = students.dropna(subset=["City"])

print("\nDataFrame after dropping rows with missing City:")
print(students)




#answer of 7

#create a csv file
Product,Category,Sales,Region
Laptop,Electronics,50000,North
Mobile,Electronics,30000,South
TV,Electronics,40000,East
Shirt,Clothing,15000,West
Jeans,Clothing,20000,North
Shoes,Clothing,18000,South
Rice,Grocery,12000,East
Wheat,Grocery,10000,West
Oil,Grocery,14000,North
Sugar,Grocery,9000,South

import pandas as pd

# Read CSV file
sales_data = pd.read_csv("sales.csv")

print("Sales Data:")
print(sales_data)

# Group by Category and calculate total Sales
category_sales = sales_data.groupby("Category").agg(
    Total_Sales=("Sales", "sum")
)

print("\nTotal Sales by Category:")
print(category_sales)

# Find top 3 products by sales
top_products = sales_data.sort_values(
    by="Sales",
    ascending=False
).head(3)

print("\nTop 3 Products by Sales:")
print(top_products)




#answer of 8
import pandas as pd

# DataFrame 1
df1 = pd.DataFrame({
    "StudentID": [101, 102, 103, 104, 105],
    "Name": ["Aman", "Rohit", "Priya", "Neha", "Karan"],
    "Department": ["CSE", "ECE", "ME", "CE", "EE"]
})

# DataFrame 2
df2 = pd.DataFrame({
    "StudentID": [101, 102, 103, 104, 105],
    "Marks": [92, 75, 88, 65, 95],
    "Grade": ["A", "B", "A", "C", "A"]
})

print("DataFrame 1:")
print(df1)

print("\nDataFrame 2:")
print(df2)

# Merge the two DataFrames on StudentID
merged_df = pd.merge(df1, df2, on="StudentID")

print("\nMerged DataFrame:")
print(merged_df)

# Display students who scored Grade A
grade_a_students = merged_df[merged_df["Grade"] == "A"]

print("\nStudents who scored Grade A:")
print(grade_a_students)






#answer of 9
import matplotlib.pyplot as plt

# -------------------------------
# Line Plot: Marks in 5 Subjects
# -------------------------------

subjects = ["Math", "Science", "English", "Computer", "History"]
marks = [85, 90, 78, 95, 88]

plt.figure(figsize=(6, 4))
plt.plot(subjects, marks, marker="o", label="Marks")

plt.title("Marks Trend Across 5 Subjects")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.legend()
plt.grid(True)

plt.show()

# -------------------------------
# Bar Chart: Marks of 5 Students
# -------------------------------

students = ["Aman", "Rohit", "Priya", "Neha", "Karan"]
student_marks = [82, 75, 91, 68, 88]

plt.figure(figsize=(6, 4))
plt.bar(students, student_marks, label="Marks")

plt.title("Marks of 5 Students")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.legend()
plt.grid(True)

plt.show()







#answer of 10
import pandas as pd
import matplotlib.pyplot as plt

# Create a dataset
data = {
    "Math": [85, 78, 90, 65, 88, 75, 92, 80, 70, 95],
    "Science": [80, 82, 89, 60, 85, 78, 90, 76, 72, 94],
    "English": [75, 70, 88, 68, 84, 72, 91, 79, 74, 93],
    "Computer": [90, 85, 95, 70, 92, 80, 98, 84, 78, 97],
    "Category": ["A", "B", "A", "C", "A", "B", "A", "B", "C", "A"]
}

df = pd.DataFrame(data)

# ---------------------------------
# Histogram for Marks Distribution
# ---------------------------------
df["Math"].plot(
    kind="hist",
    bins=5,
    title="Math Marks Distribution"
)

plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

# ---------------------------------
# Box Plot for Spread and Outliers
# ---------------------------------
df[["Math", "Science", "English", "Computer"]].plot(
    kind="box",
    title="Box Plot of Subject Marks"
)

plt.ylabel("Marks")
plt.show()

# ---------------------------------
# Pie Chart for Category Percentage
# ---------------------------------
category_count = df["Category"].value_counts()

category_count.plot(
    kind="pie",
    autopct="%1.1f%%",
    title="Category-wise Percentage"
)

plt.ylabel("")
plt.show()






#answer of 11
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# Create dataset with 50 records
np.random.seed(1)

data = {
    "Age": np.random.randint(22, 50, 50),
    "Salary": np.random.randint(25000, 100000, 50),
    "Department": np.random.choice(
        ["HR", "IT", "Finance", "Marketing"], 50
    ),
    "Experience": np.random.randint(1, 20, 50)
}

df = pd.DataFrame(data)

print(df.head())

# -----------------------------------
# Scatter Plot: Age vs Salary
# -----------------------------------
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="Age",
    y="Salary",
    hue="Department"
)

plt.title("Age vs Salary by Department")
plt.xlabel("Age")
plt.ylabel("Salary")
plt.show()

# -----------------------------------
# Heatmap: Correlation Matrix
# -----------------------------------
plt.figure(figsize=(6, 4))

correlation = df[["Age", "Salary", "Experience"]].corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")
plt.show()

# -----------------------------------
# Bar Plot: Average Salary by Department
# -----------------------------------
plt.figure(figsize=(7, 5))

sns.barplot(
    data=df,
    x="Department",
    y="Salary"
)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.show()






#answer of 12
import matplotlib.pyplot as plt

# Sample dataset
students = ["Aman", "Rohit", "Priya", "Neha", "Karan"]
marks = [85, 72, 90, 68, 78]

# Create 2x2 subplot layout
fig, axes = plt.subplots(2, 2, figsize=(10, 8))

# -----------------------
# Line Plot
# -----------------------
axes[0, 0].plot(students, marks, marker="o")
axes[0, 0].set_title("Line Plot")
axes[0, 0].set_xlabel("Students")
axes[0, 0].set_ylabel("Marks")

# -----------------------
# Scatter Plot
# -----------------------
axes[0, 1].scatter(students, marks)
axes[0, 1].set_title("Scatter Plot")
axes[0, 1].set_xlabel("Students")
axes[0, 1].set_ylabel("Marks")

# -----------------------
# Bar Chart
# -----------------------
axes[1, 0].bar(students, marks)
axes[1, 0].set_title("Bar Chart")
axes[1, 0].set_xlabel("Students")
axes[1, 0].set_ylabel("Marks")

# -----------------------
# Histogram
# -----------------------
axes[1, 1].hist(marks, bins=5)
axes[1, 1].set_title("Histogram")
axes[1, 1].set_xlabel("Marks")
axes[1, 1].set_ylabel("Frequency")

# Main Title
plt.suptitle("Different Types of Plots Using Same Dataset")

# Adjust layout
plt.tight_layout()

# Display plots
plt.show()

