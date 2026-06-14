# tradicional.py - Enfoque de Programación Tradicional (Estructurada)

def registrar_mascota():
    """
    Solicita los datos de la mascota por teclado y los retorna como un diccionario.
    """
    print("--- Registro de Mascota (Tradicional) ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota (ej. Perro, Gato): ")
    
    # Validación básica para asegurar que la edad sea un número entero
    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota (en años): "))
            break
        except ValueError:
            print("Por favor, ingrese un número válido para la edad.")
            
    return {"nombre": nombre, "especie": especie, "edad": edad}


def mostrar_informacion(mascota):
    """
    Recibe los datos de una mascota y los muestra de forma organizada en pantalla.
    """
    print("\n--- Información de la Mascota ---")
    print(f"Nombre:  {mascota['nombre']}")
    print(f"Especie: {mascota['especie']}")
    print(f"Edad:    {mascota['edad']} años")
    print("---------------------------------")


# Flujo principal del programa tradicional
if __name__ == "__main__":
    # Se registran los datos llamando a la función correspondiente
    datos_mascota = registrar_mascota()
    
    # Se muestran los datos estructurados pasándolos a la función de salida
    mostrar_informacion(datos_mascota)
