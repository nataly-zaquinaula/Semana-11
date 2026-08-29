class Producto:
    def __init__(self, codigo, nombre, categoria, precio, stock):
        if codigo == "" or nombre == "" or categoria == "":
            raise ValueError("El codigo, el nombre y la categoria no pueden estar vacios.")

        if precio <= 0:
            raise ValueError("El precio debe ser mayor a 0.")

        if stock < 0:
            raise ValueError("El stock no puede ser negativo.")

        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.stock = stock

    def mostrar_informacion(self):
        return (
            "Codigo: " + self.codigo +
            " | Nombre: " + self.nombre +
            " | Categoria: " + self.categoria +
            " | Precio: $" + str(self.precio) +
            " | Stock: " + str(self.stock)
        )

    def vender(self, cantidad):
        # Descuenta la cantidad vendida del stock disponible.
        # Quien llama a este metodo (Restaurante) es responsable
        # de haber validado antes que hay stock suficiente.
        self.stock = self.stock - cantidad

    def a_diccionario(self):
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "categoria": self.categoria,
            "precio": self.precio,
            "stock": self.stock,
        }