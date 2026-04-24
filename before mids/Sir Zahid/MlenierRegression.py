from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score
import numpy as np
iris=load_iris()
X=iris.data
y=iris.target
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model=GaussianNB()
model.fit(X_train,y_train)
prediction=model.predict(X_test)

accuracy=accuracy_score(y_test,prediction)
print(accuracy)


class LinearRegression:
    def _init_(self):
        self.theta = None

    def fit(self, X, y):
        X_with_bias = np.cumsum(np.ones((X.shape[0], 1)), axis=1) 
        self.theta = np.linalg.inv(X_with_bias.T @ X_with_bias) @ X_with_bias.T @ y

    def predict(self, X):
        X_with_bias = np.cumsum(np.ones((X.shape[0], 1)), axis=1) 
        return X_with_bias @ self.theta


X = np.array([[1, 2], [3, 4], [5, 6]])  
y = np.array([2, 4, 5])

model = LinearRegression()
model.fit(X, y)
y_pred = model.predict(X)

print("Theta:", model.theta)
print("Predictions:", y_pred)



X_train_reg = X_train[:, :3]  
y_train_reg = X_train[:, 3]   

X_test_reg = X_test[:, :3]
y_test_reg = X_test[:, 3]


reg_model = LinearRegression()


reg_model.fit(X_train_reg, y_train_reg)


reg_predictions = reg_model.predict(X_test_reg)

print(reg_predictions)


