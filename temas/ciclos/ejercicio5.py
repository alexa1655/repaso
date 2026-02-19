import math
def leerdatos():
  x=float(input("x: "))
 
  tol_input = input("tolerancia: ")
  if tol_input.endswith('%'):
    tol = float(tol_input[:-1]) / 100 
  else:
    tol = float(tol_input)
  return x,tol
def calcularAporx(x,tol):
 valorReal= math.atan(x)
 aprox=0
 k=0
 error= tol+1
 while error>tol:
   aprox+=(-1)**k * (x**(2*k+1)) / (2*k+1)
   error = math.fabs((valorReal-aprox)/ valorReal)*100
   k +=1 
 return aprox,error,k,valorReal
def mostrarresultado(aprox,error,k,valorReal):
  print("Aproximación = ", aprox)
  print("Valor real: ", valorReal)
  print("k: ",k)
  print("error = ", error)

def ejercicio_5():
    #llamadas a las funciones
    x,tol=leerdatos()
    aprox,error,k,valorReal=calcularAporx(x,tol)
    mostrarresultado(aprox,error,k,valorReal)