from modelos.venta import Venta


class Restaurante:
    def __init__(self, productos_iniciales=None, usuarios_iniciales=None, ventas_iniciales=None):
        self.productos = productos_iniciales if productos_iniciales is not None else []
        self.usuarios = usuarios_iniciales if usuarios_iniciales is not None else []
        self.ventas = ventas_iniciales if ventas_iniciales is not None else []

    # ---------- PRODUCTOS ----------

    def registrar_producto(self, producto):
        if self.buscar_producto(producto.codigo) is not None:
            print("Error: ya existe un producto con ese codigo.")
            return False

        self.productos.append(producto)
        print("Producto registrado correctamente.")
        return True

    def buscar_producto(self, codigo):
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None

    def actualizar_producto(self, codigo, nombre, categoria, precio):
        producto = self.buscar_producto(codigo)
        if producto is None:
            print("Error: no existe un producto con ese codigo.")
            return False

        if nombre != "":
            producto.nombre = nombre
        if categoria != "":
            producto.categoria = categoria
        if precio is not None:
            producto.precio = precio

        print("Producto actualizado correctamente.")
        return True

    def eliminar_producto(self, codigo):
        producto = self.buscar_producto(codigo)
        if producto is None:
            print("Error: no existe un producto con ese codigo.")
            return False

        self.productos.remove(producto)
        print("Producto eliminado correctamente.")
        return True

    def listar_productos(self):
        if len(self.productos) == 0:
            print("No hay productos registrados.")
            return

        print("\n--- LISTADO DE PRODUCTOS ---")
        for producto in self.productos:
            print(producto.mostrar_informacion())

    def mostrar_categorias(self):
        # set: usamos un conjunto para que las categorias repetidas
        # no aparezcan varias veces
        categorias = set()
        for producto in self.productos:
            categorias.add(producto.categoria)

        if len(categorias) == 0:
            print("No hay categorias registradas todavia.")
            return

        print("\n--- CATEGORIAS REGISTRADAS ---")
        for categoria in categorias:
            print("- " + categoria)

    # ---------- USUARIOS ----------

    def registrar_usuario(self, usuario):
        if self.buscar_usuario(usuario.identificacion) is not None:
            print("Error: ya existe un usuario con esa identificacion.")
            return False

        self.usuarios.append(usuario)
        print("Usuario registrado correctamente.")
        return True

    def buscar_usuario(self, identificacion):
        for usuario in self.usuarios:
            if usuario.identificacion == identificacion:
                return usuario
        return None

    def listar_usuarios(self):
        if len(self.usuarios) == 0:
            print("No hay usuarios registrados.")
            return

        print("\n--- LISTADO DE USUARIOS ---")
        for usuario in self.usuarios:
            print(usuario.mostrar_informacion())

    # ---------- VENTAS ----------

    def vender_producto(self, identificacion_usuario, codigo_producto, cantidad):
        # Relaciona un Usuario con un Producto: valida que ambos
        # existan, que la cantidad sea valida y que haya stock
        # suficiente antes de registrar la venta.
        usuario = self.buscar_usuario(identificacion_usuario)
        producto = self.buscar_producto(codigo_producto)

        if usuario is None:
            print("Error: no existe un usuario con esa identificacion.")
            return False

        if producto is None:
            print("Error: no existe un producto con ese codigo.")
            return False

        if cantidad <= 0:
            print("Error: la cantidad debe ser mayor a 0.")
            return False

        if producto.stock < cantidad:
            print("Error: no hay stock suficiente. Stock disponible: " + str(producto.stock))
            return False

        venta = Venta(usuario.identificacion, producto.codigo, cantidad)
        self.ventas.append(venta)
        producto.vender(cantidad)

        print("Venta registrada correctamente.")
        return True

    def consultar_ventas_usuario(self, identificacion_usuario):
        # list: recorremos y filtramos la coleccion de ventas para
        # quedarnos solo con las que pertenecen a este usuario
        ventas_usuario = []
        for venta in self.ventas:
            if venta.usuario_id == identificacion_usuario:
                ventas_usuario.append(venta)
        return ventas_usuario

    def mostrar_ventas_usuario(self, identificacion_usuario):
        ventas_usuario = self.consultar_ventas_usuario(identificacion_usuario)

        if len(ventas_usuario) == 0:
            print("Este usuario no tiene ventas registradas.")
            return

        print("\n--- VENTAS DEL USUARIO " + identificacion_usuario + " ---")
        for venta in ventas_usuario:
            producto = self.buscar_producto(venta.producto_codigo)
            if producto is None:
                nombre_producto = "(producto ya no existe)"
            else:
                nombre_producto = producto.nombre

            print(
                "Producto: " + venta.producto_codigo +
                " - " + nombre_producto +
                " | Cantidad: " + str(venta.cantidad)
            )