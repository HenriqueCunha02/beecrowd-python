import math

A, B, C = input().split()
A = int(A)
B = int(B)
C = int(C)

def maior_ab(a, b):
    return(a + b + abs(a -b)) / 2

maior_ab_inicial = maior_ab(A, B)

maior_final = maior_ab(maior_ab_inicial, C)

maior_final_int = int(maior_final)

print(f"{maior_final_int} eh o maior")
