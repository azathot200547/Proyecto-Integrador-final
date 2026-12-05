import re

def pedir_nombre(mensaje):
    #Pide un nombre, solo letras y espacios y lo devuelve
    while True:
        nombre = input(mensaje).strip()
        if re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúÑñÜü ]+", nombre):
            return nombre
        print("Nombre inválido. Usa solo letras y espacios.")

def pedir_texto(mensaje):
#Aqui pide un texto que no este vacio y lo devuelve
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("El campo no puede estar vacio.")


def pedir_telefono(mensaje):
    #Pide un telefono de 10 digitos y lo devuelve
    while True:
        tel = input(mensaje).strip()
        if re.fullmatch(r"\d{10}", tel):
            return tel
        print("Teléfono inválido. Deben ser 10 dígitos.")

def pedir_correo(mensaje):
    #Pide un correo electronico con formato valido y lo devuelve
    while True:
        correo = input(mensaje).strip()
        if re.fullmatch(r"[\w\.-]+@[\w\.-]+\.\w+", correo):
            return correo
        print("Correo invalido. Ejemplo: usuario@gmail.com")
