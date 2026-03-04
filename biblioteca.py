# =========================
# CLASE LIBRO
# =========================
class Libro:
    def __init__(self, titulo, autor, categoria, isbn):
        # Tupla (inmutable)
        self.datos = (titulo, autor, categoria, isbn)

    @property
    def titulo(self):
        return self.datos[0]

    @property
    def autor(self):
        return self.datos[1]

    @property
    def categoria(self):
        return self.datos[2]

    @property
    def isbn(self):
        return self.datos[3]

    def __str__(self):
        return f"{self.titulo} - {self.autor} ({self.categoria}) ISBN: {self.isbn}"


# =========================
# CLASE USUARIO
# =========================
class Usuario:
    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.libros_prestados = []

    def __str__(self):
        return f"{self.nombre} (ID: {self.id_usuario})"


# =========================
# CLASE BIBLIOTECA
# =========================
class Biblioteca:
    def __init__(self):
        self.libros = {}  # ISBN como clave
        self.usuarios = {}  # ID como clave
        self.ids_usuarios = set()  # Para IDs únicos

    # Añadir libro
    def agregar_libro(self, libro):
        self.libros[libro.isbn] = libro
        print("Libro agregado correctamente.")

    # Quitar libro
    def quitar_libro(self, isbn):
        if isbn in self.libros:
            del self.libros[isbn]
            print("Libro eliminado.")
        else:
            print("Libro no encontrado.")

    # Registrar usuario
    def registrar_usuario(self, usuario):
        if usuario.id_usuario in self.ids_usuarios:
            print("ID ya existe.")
        else:
            self.usuarios[usuario.id_usuario] = usuario
            self.ids_usuarios.add(usuario.id_usuario)
            print("Usuario registrado.")

    # Prestar libro
    def prestar_libro(self, isbn, id_usuario):
        if isbn in self.libros and id_usuario in self.usuarios:
            usuario = self.usuarios[id_usuario]
            usuario.libros_prestados.append(self.libros[isbn])
            del self.libros[isbn]
            print("Libro prestado correctamente.")
        else:
            print("Libro o usuario no encontrado.")

    # Devolver libro
    def devolver_libro(self, libro, id_usuario):
        if id_usuario in self.usuarios:
            self.libros[libro.isbn] = libro
            self.usuarios[id_usuario].libros_prestados.remove(libro)
            print("Libro devuelto.")
        else:
            print("Usuario no encontrado.")

    # Buscar libro
    def buscar_libro(self, texto):
        encontrados = [
            libro for libro in self.libros.values()
            if texto.lower() in libro.titulo.lower()
            or texto.lower() in libro.autor.lower()
            or texto.lower() in libro.categoria.lower()
        ]

        if encontrados:
            for libro in encontrados:
                print(libro)
        else:
            print("No se encontraron libros.")

    # Listar libros prestados
    def listar_prestados(self):
        for usuario in self.usuarios.values():
            if usuario.libros_prestados:
                print(f"\nLibros prestados a {usuario.nombre}:")
                for libro in usuario.libros_prestados:
                    print(libro)


# =========================
# MENÚ PRINCIPAL
# =========================
def menu():
    biblioteca = Biblioteca()

    while True:
        print("\n--- SISTEMA BIBLIOTECA ---")
        print("1. Agregar libro")
        print("2. Registrar usuario")
        print("3. Prestar libro")
        print("4. Buscar libro")
        print("5. Listar libros prestados")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            titulo = input("Título: ")
            autor = input("Autor: ")
            categoria = input("Categoría: ")
            isbn = input("ISBN: ")

            libro = Libro(titulo, autor, categoria, isbn)
            biblioteca.agregar_libro(libro)

        elif opcion == "2":
            nombre = input("Nombre: ")
            id_usuario = input("ID: ")

            usuario = Usuario(nombre, id_usuario)
            biblioteca.registrar_usuario(usuario)

        elif opcion == "3":
            isbn = input("ISBN del libro: ")
            id_usuario = input("ID del usuario: ")
            biblioteca.prestar_libro(isbn, id_usuario)

        elif opcion == "4":
            texto = input("Buscar por título, autor o categoría: ")
            biblioteca.buscar_libro(texto)

        elif opcion == "5":
            biblioteca.listar_prestados()

        elif opcion == "6":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida.")


if __name__ == "_main_":
    menu()