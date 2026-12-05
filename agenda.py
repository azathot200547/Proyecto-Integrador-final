from validaciones import pedir_nombre, pedir_telefono, pedir_correo, pedir_texto
class Contacto:
    def __init__(self, nombre, telefono, correo):
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo

    def __str__(self):
        return f"{self.nombre} | Tel: {self.telefono} | Correo: {self.correo}"
    

def agregar_contactos(contactos):
    nombre = pedir_nombre("Nombre: ")
    telefono = pedir_telefono("Telefono (10 digitos): ")
    correo = pedir_correo("Correo electronico: ")
    contactos.append(Contacto(nombre, telefono, correo))
    print(f"Contacto {nombre} agregado. ")
    return contactos

def buscar_contacto(contactos, texto):
    resultados = []
    for c in contactos:
        if texto.lower() in c.nombre.lower():
            resultados.append(c)
    return resultados

def mostrar_contactos(contactos):
    if not contactos:
        print("La agenda está vacía.")
        return
    print("\n--- Lista de contactos ---")
    for i, c in enumerate(contactos, start=1):
        print(f"{i}. {c}")

def eliminar_contacto(contactos, nombre):
    for c in contactos:
        if c.nombre.lower() == nombre.lower():
            contactos.remove(c)
            return True
    return False

def main():
    contactos = []

    while True:
        print("\n===AGENDA DE CONTACTOS===")
        print("1. Agregar contactos")
        print("2. Buscar contacto")
        print("3. Eliminar contacto")
        print("4. Ver todos los contactos")
        print("5. Salir")

        try:
            opcion = int(input("Elige una de las siguientes opciones: "))
        except ValueError:
            print("Debes escribir un numero")
            continue
        if opcion == 1:
            contactos = agregar_contactos(contactos)
        elif opcion == 2:
            texto = pedir_texto("Nombre a buscar: ")
            encontrados = buscar_contacto(contactos, texto)
            if encontrados:
                for c in encontrados:
                    print(f"→ {c}")
            else:
                print(f"No se encontró '{texto}'.")
        elif opcion == 3:
            nombre = pedir_texto("Nombre exacto a eliminar: ")
            if eliminar_contacto(contactos, nombre):
                print("Contacto eliminado.")
            else:
                print("No se encontró ese contacto.")
        elif opcion == 4:
            mostrar_contactos(contactos)
        elif opcion == 5:
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida (1-5).")


if __name__ == "__main__":
    main()