class Libro:
    def __init__(self, titulo, autor, año):
        self.titulo = titulo
        self.autor = autor
        self.año = año

    def mostrar_info(self):
        print(f"Título: {self.titulo}  Autor: {self.autor}  Año: {self.año}")


libros = []

while True:
    print("\n--- Menú Biblioteca ---")
    print("1. Agregar libro")
    print("2. Mostrar libros")
    print("3. Eliminar libro por título")
    print("4. Salir")

    opcion = input("Selecciona una opción: ")

    match opcion:
        case "1":
            titulo = input("Título: ")
            autor = input("Autor: ")

            while True:
                try:
                    año = int(input("Año de publicación: "))
                    break
                except ValueError:
                    print("Por favor, ingresa un año válido.")

            nuevo_libro = Libro(titulo, autor, año)
            libros.append(nuevo_libro)
            print("Libro agregado con éxito.")

        case "2":
            if not libros:
                print("No hay libros registrados.")
            else:
                for libro in libros:
                    libro.mostrar_info()

        case "3":
            if not libros:
                print("No hay libros para eliminar.")
            else:
                titulo_buscar = input("Título del libro a eliminar: ").lower()
                encontrado = False
                for libro in libros:
                    if libro.titulo.lower() == titulo_buscar:
                        libros.remove(libro)
                        encontrado = True
                        print("Libro eliminado.")
                        break
                if not encontrado:
                    print("No se encontró el libro.")

        case "4":
            print("Saliendo del programa...")
            break

        case _:
            print("Opción no válida. Intenta de nuevo.")
