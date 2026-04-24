import pandas as pd

"""
y=mx+c 
c=y_mean-x_mean*m
m=sum(("X-X_mean")("Y-Y_mean"))/sum(("X-X_mean")^2)
z

"""
data={
    "X":[65,75,80,89,83]
    ,"Y":[6,8,9,8,7]
}
data=pd.DataFrame(data)
x_mean=data["X"].mean()
y_mean=data["Y"].mean()
data["X-X_mean"]=data["X"]-x_mean
data["Y-Y_mean"]=data["Y"]-y_mean
data["X-X_mean_Square"]=data["X-X_mean"]**2
data["multiply_XY"]=data["X-X_mean"]*data["Y-Y_mean"]
m=data["multiply_XY"].sum()/data["X-X_mean_Square"].sum()
c=y_mean-m*x_mean
x=79
y=m*x+c

print(y)

from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

x,y=fetch_california_housing(return_X_y=True)


X_train,X_test,Y_train,Y_test=train_test_split(x,y,random_state=42,test_size=0.3)

model=LinearRegression()
model.fit(X_train,Y_train)
print("y_intercept",model.intercept_)
print("slope",model.coef_)




#