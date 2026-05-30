A = [ [1, 2],
     [3, 4] ] 
B = [ [5, 6],
     [7, 8]]
C = []

for i in range(len(A)):
     natija = []
     for j in range(len(A[i])):
          natija.append(A[i][j] + B[i][j])
     C.append(natija)
print(C)