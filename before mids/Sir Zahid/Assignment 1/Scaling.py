import pandas as P
import numpy as np
import matplotlib.pyplot as plt


np.random.seed(42)
num_records = 100


Sugarlevel = np.random.randint(70, 201, size=num_records) 
BMI = np.random.uniform(18.5, 45, size=num_records)

labels = []
for i in range(num_records):
    s = Sugarlevel[i]
    b = BMI[i]
    

    if s >= 126 and b >= 30:
        labels.append(1) 
    elif s < 100 and b < 25:
        labels.append(0)
    else:
        
        labels.append(np.random.choice([0, 1], p=[0.5, 0.5]))


df = P.DataFrame({'SugarLevel': Sugarlevel, 'BMI': BMI, 'Diabetic': labels})
df.to_csv('diabetes_dataset.csv', index=False)
print (df)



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

ds=P.read_csv("diabetes_dataset.csv")
print(ds.info())

from sklearn.preprocessing import StandardScaler


scaler = StandardScaler()


ds[['BMI_scaled', 'Sugar_scaled']] = scaler.fit_transform(ds[['BMI', 'SugarLevel']])

print(ds[['BMI_scaled', 'Sugar_scaled']].head())


print(ds)

test_data = ds.iloc[:70] 

train_data = ds.iloc[70:] 

X_test = test_data.drop(columns=['Diabetic',"SugarLevel","BMI"]).values
y_test = test_data['Diabetic'].values

X_train = train_data.drop(columns=['Diabetic',"SugarLevel","BMI"]).values
y_train = train_data['Diabetic'].values


print(f"Testing records: {len(X_test)}")  
print(f"Training records: {len(X_train)}")



K=Knn()
K.fit(X_train,y_train)
# prediction=K.predict(172,30.142417299442908)
prediction = K.predict(X_test[0])
actual = y_test[0]

predictions = np.array([K.predict(x) for x in X_test])


tp = np.sum((predictions == 1) & (y_test == 1))
tn = np.sum((predictions == 0) & (y_test == 0))
fp = np.sum((predictions == 1) & (y_test == 0))
fn = np.sum((predictions == 0) & (y_test == 1))

accuracy = (tp + tn) / (tp + tn + fp + fn)
precision = tp / (tp + fp) if (tp + fp) > 0 else 0
recall = tp / (tp + fn) if (tp + fn) > 0 else 0
f1 = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0

print(f"Metrics Results:")
print(f"TP: {tp}, TN: {tn}, FP: {fp}, FN: {fn}")
print(f"Accuracy: {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall: {recall:.4f}")
print(f"F1-score: {f1:.4f}")


plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.scatter(ds[ds['Diabetic'] == 0]['Scaled_sugar'], ds[ds['Diabetic'] == 0]['Scaled_BMI'], color='red', label='Class 0 (No)')
plt.scatter(ds[ds['Diabetic'] == 1]['Scaled_sugar'], ds[ds['Diabetic'] == 1]['Scaled_BMI'], color='blue', label='Class 1 (Yes)')
plt.xlabel('Scaled Sugar Level')
plt.ylabel('Scaled BMI')
plt.title('Scatter Plot of Dataset')
plt.legend()


plt.subplot(1, 2, 2)
cm = np.array([[tn, fp], [fn, tp]])
plt.imshow(cm, cmap='Blues', interpolation='nearest')
plt.title('Confusion Matrix Heatmap')
plt.colorbar()
classes = ['No', 'Yes']
plt.xticks([0, 1], classes)
plt.yticks([0, 1], classes)


for i in range(2):
    for j in range(2):
        plt.text(j, i, str(cm[i, j]), ha='center', va='center', color='black')

plt.tight_layout()
plt.savefig('assignment_output.png')


ds.to_csv('diabetes_scaled_output.csv', index=False)
