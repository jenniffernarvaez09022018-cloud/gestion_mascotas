# mascota.py - Definición de la Clase Mascota (Abstracción y Encapsulamiento)

class Mascota:
    """
    Clase que representa una entidad Mascota con sus atributos y comportamientos.
    """
    
    def __init__(self, nombre, especie, edad):
        """
        Método constructor que inicializa los atributos de la mascota.
        """
        self.nombre = nombre       # Atributo: Nombre de la mascota
        self.especie = especie     # Atributo: Especie (Perro, Gato, etc.)
        self.edad = edad           # Atributo: Edad en años

    def mostrar_informacion(self):
        """
        Método que imprime en consola los datos del objeto actual.
        """
        print(f"Mascota: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} años")

    def hacer_sonido(self):
        """
        Método que simula el sonido genérico de una mascota según su especie.
        """
        especie_clean = self.especie.lower()
        if "perro" in especie_clean:
            sonido = "¡Guau guau!"
        elif "gato" in especie_clean:
            sonido = "¡Miau miau!"
        else:
            sonido = "sonidos nativos de su especie."
            
        print(f"{self.nombre} hace un sonido: {sonido}")
