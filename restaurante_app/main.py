from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante
from servicios.archivo_servicio import ArchivoServicio


TEXTO_MENU = (
    "========================================",
    "           SISTEMA DE RESTAURANTE",
    "========================================",
    "1. Registrar producto",
    "2. Buscar producto",
    "3. Actualizar producto",
    "4. Eliminar producto",
    "5. Listar productos",
    "----------------------------------------",
    "6. Registrar usuario",
    "7. Listar usuarios",
    "----------------------------------------",
    "8. Vender producto",
    "9. Consultar ventas de un usuario",
    "----------------------------------------",
    "10. Mostrar categorias",
    "11. Salir",
)


def mostrar_menu():
    for linea in TEXTO_MENU:
        print(linea)


def registrar_producto(restaurante, archivo_servicio):
    print("\n--- Registrar producto ---")
    codigo = input("Codigo: ")
    nombre = input("Nombre: ")
    categoria = input("Categoria: ")
    precio_texto = input("Precio: ")
    stock_texto = input("Stock inicial: ")

    try:
        precio = float(precio_texto)
        stock = int(stock_texto)
        producto = Producto(codigo, nombre, categoria, precio, stock)
    except ValueError as error:
        print("Error: " + str(error))
        return

    registrado = restaurante.registrar_producto(producto)
    if registrado:
        archivo_servicio.guardar_productos(restaurante.productos)


def buscar_producto(restaurante, archivo_servicio):
    print("\n--- Buscar producto ---")
    codigo = input("Codigo a buscar: ")
    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("No se encontro ningun producto con ese codigo.")
    else:
        print(producto.mostrar_informacion())


def actualizar_producto(restaurante, archivo_servicio):
    print("\n--- Actualizar producto ---")
    codigo = input("Codigo del producto a actualizar: ")
    nombre = input("Nuevo nombre (Enter para no cambiar): ")
    categoria = input("Nueva categoria (Enter para no cambiar): ")
    precio_texto = input("Nuevo precio (Enter para no cambiar): ")

    precio = None
    if precio_texto != "":
        try:
            precio = float(precio_texto)
        except ValueError:
            print("Error: el precio debe ser un numero, no se actualizo.")

    actualizado = restaurante.actualizar_producto(codigo, nombre, categoria, precio)
    if actualizado:
        archivo_servicio.guardar_productos(restaurante.productos)


def eliminar_producto(restaurante, archivo_servicio):
    print("\n--- Eliminar producto ---")
    codigo = input("Codigo del producto a eliminar: ")

    eliminado = restaurante.eliminar_producto(codigo)
    if eliminado:
        archivo_servicio.guardar_productos(restaurante.productos)


def listar_productos(restaurante, archivo_servicio):
    restaurante.listar_productos()


def registrar_usuario(restaurante, archivo_servicio):
    print("\n--- Registrar usuario ---")
    identificacion = input("Identificacion: ")
    nombre = input("Nombre: ")
    correo = input("Correo: ")

    try:
        usuario = Usuario(identificacion, nombre, correo)
    except ValueError as error:
        print("Error: " + str(error))
        return

    registrado = restaurante.registrar_usuario(usuario)
    if registrado:
        archivo_servicio.guardar_usuarios(restaurante.usuarios)


def listar_usuarios(restaurante, archivo_servicio):
    restaurante.listar_usuarios()


def vender_producto(restaurante, archivo_servicio):
    print("\n--- Vender producto ---")
    identificacion_usuario = input("Identificacion del usuario: ")
    codigo_producto = input("Codigo del producto: ")
    cantidad_texto = input("Cantidad: ")

    try:
        cantidad = int(cantidad_texto)
    except ValueError:
        print("Error: la cantidad debe ser un numero entero.")
        return

    venta_exitosa = restaurante.vender_producto(identificacion_usuario, codigo_producto, cantidad)
    if venta_exitosa:
        # Una venta modifica dos colecciones: ventas y el stock del producto
        archivo_servicio.guardar_ventas(restaurante.ventas)
        archivo_servicio.guardar_productos(restaurante.productos)


def consultar_ventas_usuario(restaurante, archivo_servicio):
    print("\n--- Consultar ventas de un usuario ---")
    identificacion_usuario = input("Identificacion del usuario: ")
    restaurante.mostrar_ventas_usuario(identificacion_usuario)


def mostrar_categorias(restaurante, archivo_servicio):
    restaurante.mostrar_categorias()


def main():
    archivo_servicio = ArchivoServicio()

    # Al iniciar el programa, se cargan las tres colecciones guardadas
    productos_guardados = archivo_servicio.cargar_productos()
    usuarios_guardados = archivo_servicio.cargar_usuarios()
    ventas_guardadas = archivo_servicio.cargar_ventas()

    restaurante = Restaurante(productos_guardados, usuarios_guardados, ventas_guardadas)

    # dict: cada opcion del menu (clave) se asocia con la funcion
    # que debe ejecutarse (valor)
    acciones = {
        "1": registrar_producto,
        "2": buscar_producto,
        "3": actualizar_producto,
        "4": eliminar_producto,
        "5": listar_productos,
        "6": registrar_usuario,
        "7": listar_usuarios,
        "8": vender_producto,
        "9": consultar_ventas_usuario,
        "10": mostrar_categorias,
    }

    while True:
        print()
        mostrar_menu()
        opcion = input("Seleccione una opcion: ")

        if opcion == "11":
            print("\nSaliendo del sistema...")
            break

        funcion = acciones.get(opcion)
        if funcion is None:
            print("\nOpcion invalida, intente de nuevo.")
        else:
            funcion(restaurante, archivo_servicio)


if __name__ == "__main__":
    main()