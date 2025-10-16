#crearemos una función para calcular el área de un rectángulo o de un cuadrado
#pedimos medidas
b = float(input("Introduzca la base del rectangulo o del cuadrado en metros:"))
h = float(input("Introduzca la altura del rectángulo o del cuadrado en metros:"))
#definimos la función
def multiplicar(b,h):
    resultado = b * h
    return resultado
#fórmula para su posterior cálculo
a = multiplicar (b, h)
#interpretamos si es un cuadrado o un rectángulo
if b == h: 
    print(f"Es un cuadrado que tiene de área {a} m**2")
else:
    print(f"Es un rectángulo que tiene de área {a} m**2")

