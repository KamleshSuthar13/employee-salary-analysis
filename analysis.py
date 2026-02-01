import pandas as pd
import numpy as np

data = {
    "EmpID": [1,2,3,4,5,6,7,8,9,10],
    "Employee": ["Asha","Rohan","Meera","Kunal","Ritu","Asha","Rohan","Meera","Kunal","Ritu"],
    "Department": ["HR","IT","IT","Finance","HR","HR","IT","IT","Finance","HR"],
    "City": ["Delhi","Mumbai","Delhi","Pune","Delhi","Delhi","Mumbai","Delhi","Pune","Delhi"],
    "Salary": [50000,70000,65000,60000,52000,50000,72000,68000,61000,54000],
    "JoinDate": [
        "2022-01-15","2021-06-10","2022-03-20","2020-11-05","2023-02-01",
        "2022-01-15","2021-06-10","2022-03-20","2020-11-05","2023-02-01"
    ]
}

df = pd.DataFrame(data)
print(df)


# step 1 Inspection
print(df.head())
print(df.info())
print(df.isnull().sum())

# step 2 Data Cleaning
df["JoinDate"] = pd.to_datetime(df["JoinDate"])
df = df.drop_duplicates()

# step 3 Feature Engineering
df["Year"] = df["JoinDate"].dt.year
df["salary_lakh"] = df["Salary"]/100000
print(df)

# step 4 Descriptive Analysis
avgSalDep = df.groupby("Department")["Salary"].mean()
avgSalCity = df.groupby("City")["Salary"].mean()
departExpenses = df.groupby("Department")["Salary"].sum()
print("Average Salary per Department: ")
print(avgSalDep)
print("Average Salary per City: ")
print(avgSalCity)
print("Total Salary expense per Department: ")
print(departExpenses)

# step 5 Pivot Table
print(pd.pivot_table(df, index = ["Department", "City"], values = "Salary", aggfunc = "mean"))
print(pd.pivot_table(df, index = ["Year", "Department"], values = "Employee", aggfunc = "count"))

# step 6 Ranking & Comparison
departRank = df.groupby("Department")["Salary"].mean().rank(ascending = False)
print(departRank)
citiesRank = df.groupby("City")["Salary"].sum().rank(ascending = False)
print(citiesRank)

# step 7 Business Insights
highAvgSalDep = df.groupby("Department")["Salary"].mean().sort_values(ascending = False).head(1)
print(highAvgSalDep)
# IT pays highest avg salary

highSalCity = df.groupby("City")["Salary"].sum().sort_values(ascending = False).head(1)
print(highSalCity)
# Delhi has highest salary expense

mostEmpInYr = df.groupby("Year")["Employee"].count().sort_values(ascending = False).head(1)
print(mostEmpInYr)
# 2022 had most no. of employee joins 4

# salary pattern is in lakh also available here