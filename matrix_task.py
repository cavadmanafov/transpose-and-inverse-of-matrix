import random
import copy

print("Matris setir olcusunu daxil edin (Misal: 4) -> Verilen cixis: (4, 4): ")
dim = int(input())
matrix_dim = (dim, dim)
matris = [[random.randint(1, 10) for _ in range(matrix_dim[0])]
          for _ in range(matrix_dim[1])]

print("Orginal matris:")
for row in matris:
    print(row)

transpose = [list(column) for column in zip(*matris)]
print("Transponire edilmis matris: ")
for row in transpose:
    print(row)

# Inverse of matrix
# Formula for finding inverse of matrix is : A^-1 = adjA/detA
# For finding adjoint of matrix we need to find minors of orginal matrix elements and find their determinants, then multiply determinants with (-1)^(i+j)
# Now we need to find minor of matrix elements:


def getMatrixMinor(m, i, j):
    return [row[:j] + row[j+1:] for row in (m[:i]+m[i+1:])]
# The 2x2 determinant function:


def determinant2x2(m):
    return m[0][0]*m[1][1] - m[0][1]*m[1][0]


# Matrix of cofactors:
matrix_of_cofactors = [[((-1)**(i+j)) * determinant2x2(getMatrixMinor(matris, i, j))
                        for j in range(len(matris[0]))]
                       for i in range(len(matris))]
# Adjoint of matrix is transpose of matrix of cofactors so we need to tranpose it:
tp_matrix_of_cofactors = [list(sutun) for sutun in zip(*matrix_of_cofactors)]

# Need to defind funcion for finding 3x3 matrix determinant:


def determinant3x3(m):
    a, b, c = m[0]
    d, e, f = m[1]
    g, h, i = m[2]

    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


det_tp_matr_cof = determinant3x3(matris)

# Now according to the function we need to divide this matrix with determinant of orginal matrix:
inverse_of_matrix = [[element / det_tp_matr_cof for element in row]
                     for row in tp_matrix_of_cofactors]

print("Matrisin terse: ")
for row in inverse_of_matrix:
    print(row)
