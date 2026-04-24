import numpy as np
import pandas as pd
class Categories:
    # def __init__(self,x,y):
    #     self.train_X=x
    #     self.train_Y=y
    
    def compute_piror(self,Y):
        piror={}
        total=len(Y)
        classes=np.unique(Y)
        for C in  classes:
            Count=np.sum(Y==C)
            piror[C]=Count/total
        return piror
def compute_likelihood(self, X, y):
        likelihood = {}
        classes = np.unique(y)
        features = X.columns

        for c in classes:
            likelihood[c] = {}
          
            X_c = X[y == c]
            
            for col in features:
                likelihood[c][col] = {}
                
                counts = X_c[col].value_counts()
                total_in_class = len(X_c)
                
              
                for val in X[col].unique():

                    likelihood[c][col][val] = counts.get(val, 0) / total_in_class
                    
        return likelihood


df=pd.read_csv("Tennis.csv")
print(df)

X = df.drop(columns=['PlayTennis'])
y = df['PlayTennis']



cat = Categories()
priors = cat.compute_piror(y)
likelihoods = cat.compute_likelihood(X, y)


print(f"P(Sunny | No): {likelihoods['No']['Outlook']['Sunny']}")


        






    
