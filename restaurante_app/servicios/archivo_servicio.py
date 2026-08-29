import json
from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta

RUTA_PRODUCTOS = "datos/productos.json"
RUTA_USUARIOS = "datos/usuarios.json"
RUTA_VENTAS = "datos/ventas.json"


class ArchivoServicio:

    def _cargar_lista_diccionarios(self, ruta):
        # Metodo interno de apoyo: abre un archivo JSON y devuelve su
        # contenido como lista de diccionarios. Si el archivo no existe
        # o esta dañado, el programa igual debe poder iniciar.
        try:
            with open(ruta, "r", encoding="utf-8") as archivo:
                return json.load(archivo)
        except FileNotFoundError:
            print("No se encontro " + ruta + " todavia. Se inicia sin datos guardados.")
            return []
        except json.JSONDecodeError:
            print("Error: el archivo " + ruta + " esta dañado o no tiene formato JSON valido.")
            return []

    def _guardar_lista_diccionarios(self, ruta, lista_diccionarios):
        # Metodo interno de apoyo: guarda una lista de diccionarios
        # en el archivo JSON indicado
        try:
            with open(ruta, "w", encoding="utf-8") as archivo:
                json.dump(lista_diccionarios, archivo, indent=4, ensure_ascii=False)
        except PermissionError:
            print("Error: no se tienen permisos para guardar el archivo " + ruta + ".")

    # ---------- PRODUCTOS ----------

    def cargar_productos(self):
        datos = self._cargar_lista_diccionarios(RUTA_PRODUCTOS)
        productos = []
        for registro in datos:
            try:
                producto = Producto(
                    registro["codigo"],
                    registro["nombre"],
                    registro["categoria"],
                    registro["precio"],
                    registro["stock"],
                )
                productos.append(producto)
            except KeyError:
                print("Se encontro un producto incompleto en productos.json, se omitio.")
            except ValueError:
                print("Se encontro un producto invalido en productos.json, se omitio.")
        return productos

    def guardar_productos(self, productos):
        lista_diccionarios = []
        for producto in productos:
            lista_diccionarios.append(producto.a_diccionario())
        self._guardar_lista_diccionarios(RUTA_PRODUCTOS, lista_diccionarios)

    # ---------- USUARIOS ----------

    def cargar_usuarios(self):
        datos = self._cargar_lista_diccionarios(RUTA_USUARIOS)
        usuarios = []
        for registro in datos:
            try:
                usuario = Usuario(
                    registro["identificacion"],
                    registro["nombre"],
                    registro["correo"],
                )
                usuarios.append(usuario)
            except KeyError:
                print("Se encontro un usuario incompleto en usuarios.json, se omitio.")
            except ValueError:
                print("Se encontro un usuario invalido en usuarios.json, se omitio.")
        return usuarios

    def guardar_usuarios(self, usuarios):
        lista_diccionarios = []
        for usuario in usuarios:
            lista_diccionarios.append(usuario.a_diccionario())
        self._guardar_lista_diccionarios(RUTA_USUARIOS, lista_diccionarios)

    # ---------- VENTAS ----------

    def cargar_ventas(self):
        datos = self._cargar_lista_diccionarios(RUTA_VENTAS)
        ventas = []
        for registro in datos:
            try:
                venta = Venta(
                    registro["usuario_id"],
                    registro["producto_codigo"],
                    registro["cantidad"],
                )
                ventas.append(venta)
            except KeyError:
                print("Se encontro una venta incompleta en ventas.json, se omitio.")
        return ventas

    def guardar_ventas(self, ventas):
        lista_diccionarios = []
        for venta in ventas:
            lista_diccionarios.append(venta.a_diccionario())
        self._guardar_lista_diccionarios(RUTA_VENTAS, lista_diccionarios)