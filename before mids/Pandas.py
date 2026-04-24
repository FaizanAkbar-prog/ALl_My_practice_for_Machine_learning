import pandas as p
s1=p.Series([1,2,3,4,5,67,87])
print(s1)  

Mark=p.DataFrame({
    "Ali":[10,20,45],
    "Ahmed":[10,23,45],
    "Bilal":[11,22,33]

})
print("marks: \n",Mark)   
print("Valuse of coulounm ali and Ahmed \n", Mark[['Ali','Ahmed']]) 
print(Mark.iloc[1:3,0:2])
print("Elements Accesing using loc:-\n",Mark.loc[0,"Ali"])
# print(
# "accesing elements through loc:-",Mark.loc[1:3,["Ali","Ahmed'"]])

print('Mask',Mark['Ali']>6)
Mark.index=["Row1","Row2","Row2"]
print(Mark)
                                                                                                         