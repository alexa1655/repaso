# opcion 1: import temas.basicos.ejercicio1 as fn1
from temas.basicos.ejercicio1 import ejercicio_1
from temas.basicos.ejercicio2 import ejercicio_2
from temas.listas.ejercicio3 import ejercicio_3
from temas.condicionales.ejercicio4 import ejercicio_4
from temas.ciclos.ejercicio5 import ejercicio_5
from temas.poo.clases.ejer1poo import Ejercicio1
#           carpetas    archivo         clase


def menuPrincipal():
    while True:
        print(":: Menu ::")
        print("1. Ejercicio 1")
        print("2. Ejercicio 2")
        print("3. Ejercicio 3")
        print("4. Ejercicio 4")
        print("5. Ejercicio 5")
        print("6. Salir ")
        op= int(input("Ingrese la opcion: "))
        match (op):
            case 1:
                #ejercicio_1()
                #fn1.ejercicio_1()
                #crear el objeto de la calse
                e1 = Ejercicio1()
                #llamada al metodo a traves del objeto
                e1.leerdatos()
                e1.calculo()
                e1.mostrarresultado()
                
                print()
            case 2:
                ejercicio_2()
                print()   
            case 3:
                ejercicio_3()
                print()  
            case 4:
                ejercicio_4()
                print()  
            case 5:
                ejercicio_5()
                print() 
            case 6:
                print("Hatsa pronto...") 
                break
            case _:
                print("Opcion invalida, ingrese un valor correcto")   
                print()