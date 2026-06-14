# main.py - Ejecución y creación de objetos

# Se importa la clase Mascota desde el archivo mascota.py
from mascota import Mascota

if __name__ == "__main__":
    print("--- Gestión de Mascota (POO) ---\n")
    
    # Instanciación (creación) de al menos dos objetos de la clase Mascota
    mascota1 = Mascota("Max", "Perro", 3)
    mascota2 = Mascota("Luna", "Gato", 2)
    
    # Ejecución de los métodos definidos para el Objeto 1
    print("[Ejecutando Métodos para Mascota 1]")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()
    
    print("-" * 40)
    
    # Ejecución de los métodos definidos para el Objeto 2
    print("[Ejecutando Métodos para Mascota 2]")
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()
