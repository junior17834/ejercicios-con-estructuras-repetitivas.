"""
 Escribe un programa que pida al usuario un número entero positivo y 
 luego imprime todos los números impares desde 1 hasta el número ingresado utilizando un bucle while.
"""


numero = int(input("Ingresa un número entero positivo: "))


if numero <= 0:
    print("Por favor, ingresa un número entero positivo mayor que cero.")
else:
   
    contador = 1

    
    print(f"\n Números impares del 1 al {numero}:")
    while contador <= numero:
        if contador % 2 != 0:  
            print(contador)
        contador += 1  

    
    print("Fin del programa.")
