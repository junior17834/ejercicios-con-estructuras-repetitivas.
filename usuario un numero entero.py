"""
 Escribe un programa que pida al usuario un número entero y 
 luego imprime todos los números desde ese número hasta el 0 en orden descendente utilizando un bucle while.
"""

numero =int(input("ingrese un numero de entero positivo"))
  

if numero > 0:

   print (" El numero ingresado es positivo")

   while numero >= 0:
    print(numero)
    numero -= 1

    print("fin del programa ")


   
