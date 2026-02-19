import math
def leerdatos():
  a = int(input("a: "))
  b = int(input("b: "))
  c = int(input("c: "))
  return a,b,c
def analizarD(a,b,c):
  d=((b**2)-(4*a*c))
  if d>0:
    mensaje="La gráfica es una hipérbola"
  elif d==0:
    if a==0 and c==0:
      mensaje="La gráfica es una recta"
    else:
      mensaje="La gráfica es una parábola"
  else: 
    if a==c:
        mensaje="La gráfica es una circunferencia"
    else:
        mensaje="La gráfica es una elipse"
  return mensaje

def mostrarresultado(mensaje):
  print(mensaje)
  
def ejercicio_4():
    a,b,c=leerdatos()
    mensaje=analizarD(a,b,c)
    mostrarresultado(mensaje)