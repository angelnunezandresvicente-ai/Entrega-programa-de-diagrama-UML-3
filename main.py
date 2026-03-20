from models import *
from datetime import date

usuarios = [
    Usuario("Andres Vicente", 101, 3),
    Usuario("Jose Luis", 102, 3),
    Usuario("Maria Fernanda", 103, 3),
    Usuario("Carlos Eduardo", 104, 3),
    Usuario("Ana Sofia", 105, 3),
    Usuario("Luis Angel", 106, 3),
    Usuario("Daniela Guadalupe", 107, 3),
    Usuario("Miguel Angel", 108, 3),
    Usuario("Fernanda Isabel", 109, 3),
    Usuario("Jorge Alberto", 110, 3)
]

libros = [
    Libro(1, "Python Basico", 2020, True, "Juan Perez", "ISBN001", "Educativo"),
    Libro(2, "Java desde Cero", 2019, True, "Pedro Lopez", "ISBN002", "Tecnologia"),
    Libro(3, "Estructuras de Datos", 2021, True, "Maria Gomez", "ISBN003", "Educativo"),
    Libro(4, "Algoritmos Avanzados", 2022, True, "Carlos Ruiz", "ISBN004", "Tecnologia"),
    Libro(5, "Redes Informaticas", 2018, True, "Luis Torres", "ISBN005", "Tecnologia"),
    Libro(6, "Inteligencia Artificial", 2023, True, "Ana Martinez", "ISBN006", "Ciencia"),
    Libro(7, "Bases de Datos", 2020, True, "Miguel Sanchez", "ISBN007", "Tecnologia"),
    Libro(8, "Programacion Web", 2021, True, "Laura Diaz", "ISBN008", "Tecnologia"),
    Libro(9, "Ciberseguridad", 2022, True, "Jorge Castillo", "ISBN009", "Seguridad"),
    Libro(10, "Machine Learning", 2023, True, "Sofia Ramirez", "ISBN010", "Ciencia")
]

sucursal1 = Sucursal(1, "Centro")
sucursal2 = Sucursal(2, "Norte")

sucursal1.catalogoLocal.extend(libros[:5])
sucursal2.catalogoLocal.extend(libros[5:])

catalogo = Catalogo()
catalogo.materiales.extend(libros)

bibliotecario = Bibliotecario("Roberto Carlos", 200)

def ver_datos():
    print("\n Usuarios")
    for i, u in enumerate(usuarios):
        print(i, "-", u.nombre, "| Limite:", u.limitePrestamos, "| Prestamos:", len(u.listaActiva))

    print("\n Libos ")
    for i, l in enumerate(libros):
        estado = "Disponible" if l.disponible else "No disponible"
        print(i, "-", l.titulo, "-", estado)


def prestar_libro():
    print("\n Prestar Libro")

    ver_datos()

    u = int(input("Selecciona usuario: "))
    l = int(input("Selecciona libro: "))

    usuario = usuarios[u]
    libro = libros[l]

    if usuario.limitePrestamos <= 0:
        print("Usuario bloqueado X")
        return

    if len(usuario.listaActiva) >= usuario.limitePrestamos:
        print("El usuario ya alcanzo su limite X")
        return

    if libro.disponible:
        prestamo = Prestamo(1, date.today(), date(2026, 5, 1), usuario, libro)
        bibliotecario.gestionarPrestamo(prestamo)
        prestamo.mostrar()
    else:
        print("Libro no disponible X")


def devolver_libro():
    print("\n Devolver libro")

    for i, l in enumerate(libros):
        print(i, "-", l.titulo)

    l = int(input("Selecciona libro a devolver: "))
    libro = libros[l]

    libro.disponible = True

    # quitar de lista activa
    for u in usuarios:
        for p in u.listaActiva:
            if p.material == libro:
                u.listaActiva.remove(p)
                print("Prestamo eliminado")

    print("Libro devuelto !!! ")

def penalizar_usuario():
    print("\n penalizar o bloquear persona")

    for i, u in enumerate(usuarios):
        print(i, "-", u.nombre)

    u = int(input("Selecciona usuario: "))

    penal = Penalizacion(0, "Retraso")
    penal.calcularMulta(5)
    penal.bloquearUsuario(usuarios[u])


def buscar_autor():
    autor = input("Ingresa autor: ")
    catalogo.buscarPorAutor(autor)


def buscar_titulo():
    titulo = input("Ingresa titulo: ")
    catalogo.buscarEnTodasSucursales(titulo)


def transferir_material():
    print("\n Transferir personas")

    for i, l in enumerate(libros):
        print(i, "-", l.titulo)

    l = int(input("Selecciona libro: "))
    print("1. Centro  2. Norte")
    s = int(input("Selecciona sucursal destino: "))

    destino = sucursal1 if s == 1 else sucursal2

    bibliotecario.transferirMaterial(libros[l], destino)


while True:
    print("\n Menu")
    print("1. Ver datos")
    print("2. Prestar libro")
    print("3. Devolver libro")
    print("4. Penalizar usuario")
    print("5. Buscar por autor")
    print("6. Buscar por titulo")
    print("7. Transferir material")
    print("8. Salir")

    op = input("Selecciona opcion: ")

    if op == "1":
        ver_datos()

    elif op == "2":
        prestar_libro()

    elif op == "3":
        devolver_libro()

    elif op == "4":
        penalizar_usuario()

    elif op == "5":
        buscar_autor()

    elif op == "6":
        buscar_titulo()

    elif op == "7":
        transferir_material()

    elif op == "8":
        print("Programa finalizado")
        break

    else:
        print("Opcion invalida")