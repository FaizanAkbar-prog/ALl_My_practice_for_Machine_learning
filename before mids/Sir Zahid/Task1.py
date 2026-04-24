import pandas as pd


df = pd.read_csv('Sir Zahid/titanic.csv')
print("Loaded data rows and columns:", df.shape)
print(df.head())
print(df.tail())


print("\nMissing values per column:")
print(df.isnull().sum())


mean_age = df['Age'].mean()
df['Age'] = df['Age'].fillna(mean_age)


df = df.drop('Cabin', axis=1)


name_mode = df['Embarked'].mode()[0]
df['Embarked'] = df['Embarked'].fillna(name_mode)


df = df.drop(['PassengerId', 'Name', 'Ticket'], axis=1)


df['Sex'] = df['Sex'].map({'male': 1, 'female': 0})


df['Embarked'] = df['Embarked'].map({'C': 0, 'Q': 1, 'S': 2})

df['Age'] = (df['Age'] - df['Age'].min()) / (df['Age'].max() - df['Age'].min())
df['Fare'] = (df['Fare'] - df['Fare'].min()) / (df['Fare'].max() - df['Fare'].min())


X = df.drop('Survived', axis=1) 
y = df['Survived']             

print("\nFinal Processed Features (X):")
print(X.head())
print("\nFinal Target (y):")
print(y.head())