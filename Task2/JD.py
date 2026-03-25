#https://github.com/reinoudvl/PROGNUM-repo.git

D = float(input("day"))
M = float(input("month"))
Y = float(input("year"))

JD = 367*Y -7*int(int(Y+(M+9)/12)/4) - 3*int(int(int(Y+int((M-9)/7))/100 + 1)/4) + int((275*M)/9) + D + 1721029-0.5
print(JD)

D = float(input("Birth day"))
M = float(input("Birth month"))
Y = float(input("Birth year"))

D2 = 8
M2 = 3
Y2 = 2026

dayago =  (367*Y2 -7*int(int(Y2+(M2+9)/12)/4) - 3*int(int(int(Y2+int((M2-9)/7))/100 + 1)/4) + int((275*M2)/9) + D2 + 1721029-0.5) - JD
print(dayago)
print(f"in weeks ,{dayago/(52.177457)}") # mmh yes  