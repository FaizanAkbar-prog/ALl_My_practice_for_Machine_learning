import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder
le=LabelEncoder()
df=pd.read_csv("Machine Learning/job_placement.csv")
print(df)
print('missing values\n',df.isnull().sum())
print('fill the missing values using mean')
df["CGPA"]=df["CGPA"].fillna(df["CGPA"].mean())
df["IQ"]=df["IQ"].fillna(df["IQ"].mean())
df["Profile_Score"]=df["Profile_Score"].fillna(df["Profile_Score"].mean())
df["Stream"]=df["Stream"].fillna(df["Stream"].mode()[0])
print(df)

df['Stream']=le.fit_transform(df['Stream'])
df['Gender']=le.fit_transform(df['Gender'])
df['Internship']=le.fit_transform(df['Internship'])



class KNN:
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
X = df.drop(["Placed"],axis=1)
y = df["Placed"]






print(df)

knn = KNN(k=3)
knn.fit(X, y)



new_employee = [3.5,95.0,2.0,1,2,1]
prediction = knn.predict(new_employee)
print(f"Placement prediction: {prediction}")