import math
def leerdatos():
  n=int(input("n: "))
  return n
def calcularFn(n):
  fn=math.sqrt(2*math.pi)*math.e**(-n)*(n**(n+0.5))
  return fn
def mostrarresultado(fn):
  print("Aproximación al factorial de nuemro= ", fn)
  
def ejercicio_2():
    n=leerdatos()
    fn=calcularFn(n)
    mostrarresultado(fn)