class Usuario:
    def __init__(self, identificacion, nombre, correo):
        if identificacion == "" or nombre == "" or correo == "":
            raise ValueError("La identificacion, el nombre y el correo no pueden estar vacios.")

        self.identificacion = identificacion
        self.nombre = nombre
        self.correo = correo

    def mostrar_informacion(self):
        return (
            "Identificacion: " + self.identificacion +
            " | Nombre: " + self.nombre +
            " | Correo: " + self.correo
        )

    def a_diccionario(self):
        return {
            "identificacion": self.identificacion,
            "nombre": self.nombre,
            "correo": self.correo,
        }