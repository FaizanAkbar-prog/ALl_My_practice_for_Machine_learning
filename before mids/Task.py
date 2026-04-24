import pandas as pd
df = pd.read_csv('employees_full.csv')
# print("Loaded data\n", df)
# # print(df.head())
# salary_series = df['Salary']
# print(salary_series)
result = df.loc[df['Salary'] > 50000, ['Name', 'Salary']]
print(result)
# print(df.iloc[0:4, 0:3])
# valid_age_mean = df.loc[(df['Age'] >= 18) & (df['Age'] <= 60), 'Age'].mean()
# print("Mean age of employees (18–60):", valid_age_mean)
# mean_age = df.loc[(df['Age'] >= 18) & (df['Age'] <= 60), 'Age'].mean()

# mean_age = valid_age_mean
# df['Age'] = df['Age'].apply(lambda x: mean_age if pd.isna(x) or x < 18 or x > 60 else x)
# print("Final Age column after filling invalid/missing values:")
# print(df['Age'])
# print("Updated Age column:")
# print(df['Age'])
# name_mode = df['Name'].mode()
# print("Mode of Name column:")
# print(name_mode)
# name_mode = df['Name'].mode()[0]
# df['Name'] = df['Name'].fillna(name_mode)
# print("Name column after filling missing values:")
# print(df['Name'])
# mean_salary = df['Salary'].mean()
# print("Mean Salary of employees:", mean_salary)
# mean_salary = df['Salary'].mean()
# df['Salary'] = df['Salary'].fillna(mean_salary)
# print("Salary column after filling missing values:")
# print(df['Salary'])
# df = df.drop_duplicates(keep='first')
# print("Dataframe after removing duplicates:")
# print(df)
# mean_age = df.loc[(df['Age'] >= 18) & (df['Age'] <= 60), 'Age'].mean()
# df.loc[(df['Age'] < 18) | (df['Age'] > 60), 'Age'] = mean_age
# df['Age'] = df['Age'].fillna(mean_age)
# name_mode = df['Name'].mode()[0]
# df['Name'] = df['Name'].fillna(name_mode)
# mean_salary = df['Salary'].mean()
# df['Salary'] = df['Salary'].fillna(mean_salary)
# df = df.drop_duplicates(keep='first')
# print("Cleaned DataFrame:")
# print(df)

# valid_age_mean = df.loc[(df['Age'] >= 18) & (df['Age'] <= 60), 'Age'].mean()
# print("Mean age of employees (18–60):", valid_age_mean)
# mean_age = df.loc[(df['Age'] >= 18) & (df['Age'] <= 60), 'Age'].mean()
# df.loc[(df['Age'] < 18) | (df['Age'] > 60), 'Age'] = mean_age

