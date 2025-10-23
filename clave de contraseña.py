"""
 Escribe un programa que pida al usuario ingresar una contraseña y repita la solicitud mientras la contraseña ingresada sea incorrecta. 
 El programa debe continuar hasta que el usuario ingrese la contraseña correcta. Utiliza una estructura while para simular un do while.

"""

clave_correcta = "JuniorUnad2"


while True:

    clave_ingresada = input("Ingresa la contraseña: ")


    if clave_ingresada == clave_correcta:
        print("¡Contraseña correcta! Acceso permitido.")
        break  
    else:
        print("Contraseña incorrecta. Intenta nuevamente.")

