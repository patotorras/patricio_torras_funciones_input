"""
Realizar una función para pedir un número por consola. La misma deberá seguir el siguiente prototipo:



En donde:
mensaje: es el mensaje que se va a imprimir antes de pedirle al usuario el dato por consola.
mensaje_error: mensaje de error en el caso de que el dato ingresado sea invalido.
mínimo: valor mínimo admitido (inclusive)
máximo: valor máximo admitido (inclusive)
reintentos: cantidad de veces que se volverá a pedir el dato en caso de error.
"""

from validaciones import validar_float
from validaciones import validar_numero
from validaciones import validar_str


mensaje_error_float = "El numero ingresado no es correcto\nDebe ingresar un numero entre {minimo} y {maximo}"
mensaje_error_numero = "El numero ingresado no es correcto\nDebe ingresar un numero entre {minimo} y {maximo}\n El decimal debe estar expresado con el signo punto (.)"
mensaje_error_string = "El string ingresado no es correcto\nDebe ingresar un string de menos de 9 letras."

def get_int(mensaje:str, mensaje_error_numero:str, minimo:int, maximo:int, reintentos:int) -> int|None:
    "Pide un número al usuario por consola, validando que sea un entero dentro de un rango específico."
    for i in range(reintentos + 1):
        respuesta = input(mensaje)
        
        if validar_numero(respuesta): 
            numero = int(respuesta)
            
            if minimo <= numero <= maximo:
                print("Número válido ingresado:", numero)
                return numero
        
        print(mensaje_error_numero.format(minimo=minimo, maximo=maximo))
        reintentos += 1
    print("Ha superado el número máximo de intentos.")     
    return None


def get_float(mensaje, mensaje_error_float:str, minimo:int, maximo:int, reintentos:int) -> float|None:
    "Pide un número al usuario por consola, validando que sea un decimal dentro de un rango específico."
    for i in range(3):
        respuesta = input(mensaje)    
        if validar_float(respuesta): 
            numero = float(respuesta)
            
            if minimo <= numero <= maximo:
                print("Número válido ingresado:", numero, 4, 5)
                
                return numero

            
        print(mensaje_error_float.format(minimo=4, maximo=5))
        reintentos += 1
        
            
    print("Ha superado el número máximo de intentos.")    
    return None



def get_str(mensaje: str, mensaje_error_string: str, reintentos: int) -> str | None:
    for i in range(reintentos + 1):
        respuesta = input(mensaje)
        if validar_str(respuesta):
            return respuesta
        else:
            print(mensaje_error_string)
            print("Error: El dato ingresado no es válido.")
            reintentos += 1
            
    print("Ha superado el número máximo de intentos.")
    return None

