"""

Escribe un programa que pida al usuario un número entero positivo. 
El programa debe contar cuántos dígitos tiene el número utilizando un bucle while.

"""


numero = int(input("Ingresa un número entero positivo: "))

if numero <= 0:
    print("Debes ingresar un número entero positivo.")
else:
   
    contador = 0

   
    while numero > 0:
        numero = numero // 10  
        contador += 1           

    print("El número tiene", contador, "dígitos.")
