"""

Escribe un programa que imprime la serie de Fibonacci hasta el enésimo término, 
donde el valor de n lo ingresa el usuario, utilizando un bucle for.
"""


n = int(input("Ingresa el número de términos de la serie de Fibonacci: "))

if n <= 0:
    print("Por favor, ingresa un número entero positivo mayor que 0.")
else:
   
    a, b = 0, 1
    print("\nSerie de Fibonacci:")

    if n == 1:
        print(a)
    elif n == 2:
        print(a, b)
    else:
    
        print(a, b, end=" ")
    
        for i in range(3, n + 1):  
            c = a + b
            print(c, end=" ")
            a = b
            b = c

    print("Fin del programa.")

