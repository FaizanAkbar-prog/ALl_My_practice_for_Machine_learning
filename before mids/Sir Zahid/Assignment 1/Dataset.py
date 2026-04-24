import numpy as np
import pandas as P
import random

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

