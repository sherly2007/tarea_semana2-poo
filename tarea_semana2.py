# ------------------------------------------------------------
# Programación Orientada a Objetos - Semana 2
# Estudiante: Sherly Lizeth Grefa Aguinda
# Descripción: Clase Libro
# ------------------------------------------------------------

# Definición de la Clase
class Libro:
    # Metodo Constructor con 4 atributos
    def __init__(self, titulo, autor, genero, paginas):
        self.titulo = titulo
        self.autor = autor
        self.genero = genero
        self.paginas = paginas

    # Metodo 1: Mostrar Informacion
    def mostrar_datos(self):
        print("=====================================")
        print("TITULO : ", self.titulo)
        print("AUTOR  : ", self.autor)
        print("GENERO : ", self.genero)
        print("PAGINAS: ", self.paginas)
        print("=====================================")

    # Metodo 2: Evaluar tamaño
    def evaluar_tamano(self):
        if self.paginas > 300:
            return "Resultado: Es un libro largo"
        else:
            return "Resultado: Es un libro corto"


# CREACION DE OBJETOS (2 objetos diferentes)
libro1 = Libro("El Principito", "Antoine de Saint-Exupery", "Fabula", 96)
libro2 = Libro("Cien años de soledad", "Gabriel Garcia Marquez", "Novela", 417)


# EJECUCION DEL PROGRAMA
if __name__ == "__main__":
    print("EJECUTANDO PROGRAMA\n")

    # Usar objeto 1
    libro1.mostrar_datos()
    print(libro1.evaluar_tamano())

    print("\n")

    # Usar objeto 2
    libro2.mostrar_datos()
    print(libro2.evaluar_tamano())
