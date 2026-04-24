import pandas as pd
import numpy as np

data = {
    "Imbd": [8.0, 6.2, 7.2, 8.2],
    "Duration": [160, 170, 168, 155],
    "Geonra": ["Action", "Action", "Comedy", "Comedy"]
}
df = pd.DataFrame(data)

class Knn:
    def __init__(self, k=3):
        self.k = k
        self.train_X = None
        self.train_Y = None

    def fit(self, trainX, trainY):
        # Convert DataFrame to NumPy array for calculation
        self.train_X = np.asarray(trainX, dtype=float)
        self.train_Y = np.asarray(trainY) # Ensure Y is an array for indexing

    def predict(self, newRec):
        newRec = np.asarray(newRec, dtype=float)  
        
        # Euclidean Distance calculation
        diff = self.train_X - newRec
        square = diff**2
        sumvalue = np.sum(square, axis=1)  
        distance = np.sqrt(sumvalue)
        
        # Get labels of the k nearest neighbors
        nearest_indexes = np.argsort(distance)[:self.k]
        labels = self.train_Y[nearest_indexes]
        
        # Voting mechanism
        unique, count = np.unique(labels, return_counts=True)
        return unique[np.argmax(count)]
    
X = df.drop(columns="Geonra", axis=1) 
Y = df["Geonra"]   

# Initialize and fit
knn = Knn(k=3)
knn.fit(X, Y)

# Call predict on the instance 'knn' with a single list [7.4, 144]
prediction = knn.predict([7.4, 144])
print(f"The predicted genre is: {prediction}")