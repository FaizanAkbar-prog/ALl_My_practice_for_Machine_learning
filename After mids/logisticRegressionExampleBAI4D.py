from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
# from sklearn.model_selection import train_test_split
X, y = load_breast_cancer(return_X_y=True)
import joblib
# trainX,testX, trainY, testY = train_test_split(
#     X, y, random_state=20, test_size=0.2
# )
losgisticRegression = LogisticRegression(
    max_iter=100,penalty='elasticnet', l1_ratio=0.3
)
# losgisticRegression.fit(trainX, trainY)


# joblib.dump(losgisticRegression,'logistic.pkl')
# print('Model saved')

model = joblib.load('logistic.pkl')
result = model.predict(X[0].reshape(1,-1))
print('Result',result)
prob = model.predict_proba(X[0].reshape(1,-1))
print('Probabiltiy',prob)