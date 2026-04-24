Y=["dog","cat","dog","cat","cat","cat"]
yint=["dog","dog","cat","cat","cat","cat"]
Tp=0
FP=0
FN=0
TN=0
postive="dog"
for x,y in zip(Y,yint):
    if x==postive and y==postive:
        Tp+=1
    if x!=postive and y==postive:
        FP+=1
    if x==postive and y!=postive:
        TN+=1
    else:
        FN+=1
print("True positve:=",Tp)
print("\n False positive:=",FP)  
print("\n False Negative:=",FN)    
print("\n True Negatieve:=",TN)           


