A, B, C = input().split()
A = float(A)
B = float(B)
C = float(C)

pi =  3.14159

triangle = (A * C) / 2
circle = pi * (C**2)
trapezoid = ((A + B) * C) / 2
square = B**2
rectangle = A * B

print(
    f"TRIANGULO: {triangle:.3f}\n"
    f"CIRCULO: {circle:.3f}\n"
    f"TRAPEZIO: {trapezoid:.3f}\n"
    f"QUADRADO: {square:.3f}\n"
    f"RETANGULO: {rectangle:.3f}"
)
