from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import CategoricalNB
from sklearn.preprocessing import OrdinalEncoder
import pandas as pd
data=pd.read_csv("Tennis.csv")
x=data.iloc[:,:-1]
y=data.iloc[:-1]
Encder=OrdinalEncoder()
x_encoded=Encder.fit_transform(x)
X_train,Y_train,X_test,Y_test=train_test_split(x_encoded,y,random_state=42,test_size=0.3)
model=CategoricalNB()
model.fit(X_train,Y_train)