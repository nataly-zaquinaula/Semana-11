class Venta:
    def __init__(self, usuario_id, producto_codigo, cantidad):
        self.usuario_id = usuario_id
        self.producto_codigo = producto_codigo
        self.cantidad = cantidad

    def mostrar_informacion(self):
        return (
            "Usuario: " + self.usuario_id +
            " | Producto: " + self.producto_codigo +
            " | Cantidad: " + str(self.cantidad)
        )

    def a_diccionario(self):
        return {
            "usuario_id": self.usuario_id,
            "producto_codigo": self.producto_codigo,
            "cantidad": self.cantidad,
        }