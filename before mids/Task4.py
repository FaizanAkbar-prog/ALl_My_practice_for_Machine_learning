import numpy as NP
import matplotlib.pyplot as M
import seaborn as S

Y = ["dog","cat","dog","cat","cat","cat"]        # actual
yint = ["dog","dog","cat","cat","cat","cat"]    # predicted

TP = FP = FN = TN = 0
positive = "dog"

for actual, pred in zip(Y, yint):
    if actual == positive and pred == positive:
        TP += 1
    elif actual != positive and pred == positive:
        FP += 1
    elif actual == positive and pred != positive:
        FN += 1
    else:
        TN += 1

print("True Positive =", TP)
print("False Positive =", FP)
print("False Negative =", FN)
print("True Negative =", TN)

# Confusion Matrix
Matrix = NP.array([[TP, FN],
                   [FP, TN]])

S.heatmap(Matrix, annot=True, cmap="Blues",
          xticklabels=["Dog", "Cat"],
          yticklabels=["Dog", "Cat"])
M.xlabel("Predicted")
M.ylabel("Actual")
M.show()
