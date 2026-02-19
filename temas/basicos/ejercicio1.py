import math
def leerdatos():
  a=int(input("a: "))
  b=int(input("b: "))
  c=int(input("c: "))
  return a,b,c
def calculo(a,b,c):
  x=(math.sqrt(b-a**2))/c
  return x
def mostrarresultado(x):
  print("x=",x)
  
def ejercicio_1():
    a,b,c=leerdatos()
    x=calculo(a,b,c)
    mostrarresultado(x)
