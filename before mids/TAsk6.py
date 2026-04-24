import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix, accuracy_score
data = pd.read_csv("Sir Zahid/job_placement.csv")
x = data.drop(columns="Placed")
y = data["Placed"]
trainx, testx, trainy, testy = train_test_split(
    x, y,
    test_size=0.3,
    random_state=10
    
)
knn = KNeighborsClassifier(n_neighbors=3,
                           weights='uniform',
                           algorithm="auto"
                           )
knn.fit(trainx, trainy)
y_pred = knn.predict(testx)
acc = accuracy_score(testy, y_pred)
print("Accuracy:", acc)
cm = confusion_matrix(testy, y_pred)
print("Confusion Matrix:\n", cm)