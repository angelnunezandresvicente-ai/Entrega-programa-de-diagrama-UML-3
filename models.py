from datetime import date

# -------- MATERIAL --------
class Material:
    def __init__(self, idMaterial, titulo, anioPublicacion, disponible):
        self.idMaterial = idMaterial
        self.titulo = titulo
        self.anioPublicacion = anioPublicacion
        self.disponible = disponible

    def mostrar(self):
        print(self.idMaterial, self.titulo, self.anioPublicacion, self.disponible)


class Libro(Material):
    def __init__(self, idMaterial, titulo, anioPublicacion, disponible, autor, isbn, genero):
        super().__init__(idMaterial, titulo, anioPublicacion, disponible)
        self.autor = autor
        self.isbn = isbn
        self.genero = genero


class Revista(Material):
    def __init__(self, idMaterial, titulo, anioPublicacion, disponible, edicion, periodicidad):
        super().__init__(idMaterial, titulo, anioPublicacion, disponible)
        self.edicion = edicion
        self.periodicidad = periodicidad


class MaterialDigital(Material):
    def __init__(self, idMaterial, titulo, anioPublicacion, disponible, tipoArchivo, urlDescarga, tamañoMB):
        super().__init__(idMaterial, titulo, anioPublicacion, disponible)
        self.tipoArchivo = tipoArchivo
        self.urlDescarga = urlDescarga
        self.tamañoMB = tamañoMB


# -------- PERSONAS --------
class Persona:
    def __init__(self, nombre, idPersona):
        self.nombre = nombre
        self.idPersona = idPersona


class Usuario(Persona):
    def __init__(self, nombre, idPersona, limitePrestamos):
        super().__init__(nombre, idPersona)
        self.limitePrestamos = limitePrestamos
        self.listaActiva = []


class Bibliotecario(Persona):
    def gestionarPrestamo(self, prestamo):
        prestamo.material.disponible = False
        prestamo.usuario.listaActiva.append(prestamo)
        print("Prestamo realizado")

    def transferirMaterial(self, material, sucursalDestino):
        sucursalDestino.catalogoLocal.append(material)
        print("Material transferido")


# -------- SUCURSAL --------
class Sucursal:
    def __init__(self, idSucursal, nombre):
        self.idSucursal = idSucursal
        self.nombre = nombre
        self.catalogoLocal = []


# -------- PRESTAMO --------
class Prestamo:
    def __init__(self, idPrestamo, fechaInicio, fechaDevolucion, usuario, material):
        self.idPrestamo = idPrestamo
        self.fechaInicio = fechaInicio
        self.fechaDevolucion = fechaDevolucion
        self.usuario = usuario
        self.material = material

    def mostrar(self):
        print(self.usuario.nombre, "->", self.material.titulo)


# -------- PENALIZACION --------
class Penalizacion:
    def __init__(self, monto, motivo):
        self.monto = monto
        self.motivo = motivo
        self.pagada = False

    def calcularMulta(self, dias):
        self.monto = dias * 10
        print("Multa:", self.monto)

    def bloquearUsuario(self, usuario):
        usuario.limitePrestamos = 0
        print("Usuario bloqueado")


class Catalogo:
    def __init__(self):
        self.materiales = []

    def buscarPorAutor(self, autor):
        for m in self.materiales:
            if hasattr(m, "autor") and m.autor == autor:
                print("Encontrado:", m.titulo)

    def buscarEnTodasSucursales(self, titulo):
        for m in self.materiales:
            if titulo.lower() in m.titulo.lower():
                print("Encontrado:", m.titulo)