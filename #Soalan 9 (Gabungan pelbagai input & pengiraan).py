#Soalan 9 (Gabungan pelbagai input & pengiraan)
name = input("The student name is : ")
BM = int(input("Subject BM mark : "))
BI = int(input("Subject BI mark : "))
math = int(input("Subject Math marks : "))
total = BM + BI + math
average = (BM + BI + math)/3
print("The total marks is :", total)
print("The average marks is :", average)