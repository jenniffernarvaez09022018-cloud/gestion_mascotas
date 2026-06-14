# Tarea Semana 3: Programación Tradicional vs. Programación Orientada a Objetos

**Estudiante:** [Jenniffer Elizabeth Achina Narvaez]  
**Asignatura:** Programación Orientada a Objetos  

---

## 📋 Descripción del Proyecto
Este proyecto contiene un sistema básico de gestión de mascotas desarrollado bajo dos enfoques de programación diferentes en el lenguaje Python:
1. **Programación Tradicional (Estructurada):** Utiliza variables, estructuras de datos nativas (diccionarios) y funciones independientes para capturar y desplegar la información de una mascota.
2. **Programación Orientada a Objetos (POO):** Modela la entidad "Mascota" como una clase abstracta, encapsulando los datos (atributos) y los comportamientos (métodos) en objetos independientes y reutilizables.

---

## 🛠️ Estructura del Repositorio
El código está organizado exactamente según los requerimientos solicitados:
- `programacion_tradicional/tradicional.py`: Archivo de ejecución con enfoque secuencial y funciones.
- `programacion_poo/mascota.py`: Módulo que contiene la definición de la clase `Mascota`.
- `programacion_poo/main.py`: Punto de entrada del programa POO que instancia y ejecuta los objetos.

---

## 💭 Reflexión: Diferencias entre Programación Tradicional y POO

Al implementar el mismo problema bajo ambos paradigmas se evidencian las siguientes diferencias críticas:

*   **Organización del Código:** En la programación tradicional, los datos y las funciones que los manipulan están separados (las funciones reciben los datos de forma externa). En cambio, en la POO, los datos (atributos) y el comportamiento (métodos) coexisten de manera íntima dentro de un mismo bloque lógico llamado Clase.
*   **Gestión de la Información:** El enfoque tradicional requiere estructurar la información manualmente mediante variables sueltas o colecciones (como diccionarios), lo cual puede volverse inmanejable si el sistema crece. La POO utiliza la **abstracción**, permitiendo crear un molde personalizado (`Mascota`) que asegura que cada nueva entidad tenga de forma obligatoria e idéntica la misma estructura interna.
*   **Escalabilidad y Mantenibilidad:** Si se requiriera agregar una nueva funcionalidad (por ejemplo, calcular la edad humana de la mascota), en la programación tradicional se tendría que pasar la variable por múltiples funciones nuevas. En POO, simplemente se añade un método dentro de la clase `Mascota` y de forma automática todos los objetos creados ganarán esa nueva capacidad, lo que optimiza la reutilización de código y disminuye errores.
