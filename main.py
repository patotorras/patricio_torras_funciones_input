from input import get_float
from input import get_int
from input import get_str
from validaciones import validar_numero
from input import mensaje_error_float, mensaje_error_numero, mensaje_error_string

def mostrar_menu():
    print("Bienvenido al programa de nivelación.")
    print("Vamos a evaluar su capacidad para respetar consignas.")
    opcion1 = "1. Ingresar un número entero entre 1 y 10."
    opcion2 = "2. Ingresar un número decimal entre 4 y 5."
    opcion3 = "3. Ingresar una palabra de menos de 9 letras."
    opcion = input("Ingrese una opción del menú: \n {opcion1}\n {opcion2}\n {opcion3}\n".format(opcion1=opcion1, opcion2=opcion2, opcion3=opcion3))
    return opcion


def main():
    resultado = mostrar_menu()
    
    if resultado.isdigit():
        opcion = int(resultado)
        
        
        if opcion == 1:
            get_int ("Ingrese un numero entre 1 y 10: ",mensaje_error_numero, 1,10,1)
        elif opcion == 2:
            get_float("Ingrese un número entre 4 y 5: ", mensaje_error_float, 4, 5, 3)
        elif opcion == 3:
            get_str("Ingrese una palabra de menos de 9 letras: ", mensaje_error_string, 8) 
        else:
            print("Opción no válida.")
    else:
        print("La opción ingresada no es un número válido.")

if __name__ == "__main__":
    main()