numero = int
string = str


def validar_numero(numero):
    "Valida que el número ingresado sea un número entero dentro de un rango específico."
    if numero.isdigit():
        numero = int(numero)
        return True
    else:
        return False
    
def validar_float(numero):
    "Valida que el número ingresado sea un número decimal dentro de un rango específico."
    if numero.replace('.', '', 1).isdigit():
        numero = float(numero)
        return True
    else:
        return False
    
def validar_str(string):
    "Valida que el string ingresado sea un string y la cantidad de letras del mismo."    
    if string.isalpha():
        cantidad_letras = len(string)
        if cantidad_letras <= 8:
            for letra in string:
                print(letra)
            print(f"Cantidad de letras: {cantidad_letras}")
            return True
    
    return False
    