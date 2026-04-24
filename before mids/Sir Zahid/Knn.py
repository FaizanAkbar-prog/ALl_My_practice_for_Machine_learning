import numpy as np
import pandas as pd
class Knn:
    def __init__(self,k=3):
        self.k=k
        self.train_X=None
        self.train_Y=None
    def fit(self,trainX,trainY):
        self.train_X=np.asarray(trainX,dtype=float)
        self.train_Y=trainY
    def predict(self,newRec):
        newRec=np.asarray(newRec,dtype=float)  
        diff=self.train_X-newRec
        square=diff**2
        sumvalue=np.sum(square,axis=1)  
        distance=np.sqrt(sumvalue)
        nearest_indexes=np.argsort(distance)[0:self.k]
        labels=self.train_Y[nearest_indexes]
        unique,count=np.unique(labels,return_counts=True)
        return unique[np.argmax(count)]

df=pd.read_csv("Machine Learning/Sir Zahid/job_placement.csv")   


X = df[["CGPA", "Programming_Score"]]
y = df["Placed"]


knn = Knn()
knn.fit(X, y)


new_student = [3.5, 80]  
prediction = knn.predict(new_student)
print("Placement prediction:-",prediction)

