# Sistema de Restaurante
Estudiante: Nataly Zaquinaula
## Descripcion del sistema
Programa de consola en Python que administra productos, usuarios y ventas de un restaurante. Esta version incorpora la operacion de venta, que relaciona a un Usuario con un Producto: valida que exista stock suficiente, registra la venta y descuenta el stock disponible. Ademas, la persistencia en JSON ahora cubre las tres colecciones: productos, usuarios y ventas.
## Estructura del proyecto
restaurante_app/
├── datos/
│   ├── productos.json
│   ├── usuarios.json
│   └── ventas.json
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── usuario.py
│   └── venta.py
├── servicios/
│   ├── __init__.py
│   ├── archivo_servicio.py
│   └── restaurante.py
├── main.py
└── README.md
## Responsabilidad de cada archivo
modelos/producto.py: clase Producto. Ahora incluye el atributo stock, valida que nunca sea negativo, y tiene el metodo vender(cantidad) que descuenta unidades vendidas.
modelos/usuario.py: clase Usuario. Ahora valida sus datos y puede convertirse a diccionario para guardarse en JSON.
modelos/venta.py: clase nueva de esta semana. Representa la relacion entre un Usuario y un Producto: guarda la identificacion del usuario, el codigo del producto y la cantidad vendida.
servicios/restaurante.py: administra las tres colecciones en memoria y las reglas de negocio, incluida vender_producto() (valida usuario, producto, cantidad y stock antes de registrar la venta) y consultar_ventas_usuario() (recorre y filtra la lista de ventas).
servicios/archivo_servicio.py: UNICA clase responsable de leer y escribir productos.json, usuarios.json y ventas.json, con with open(), json.load() y json.dump().
main.py: crea los servicios, carga las tres colecciones al iniciar, muestra el menu y pide guardar el archivo correspondiente despues de cada operacion que modifique una coleccion.
## Relacion Usuario + Producto -> Venta
Una venta no es solo restar stock: queda registrada como un objeto Venta dentro de una coleccion propia. El flujo de vender_producto() es:
Se busca al usuario por su identificacion.
Se busca el producto por su codigo.
Se valida que ambos existan, que la cantidad sea mayor a 0 y que haya stock suficiente.
Se crea el objeto Venta y se agrega a la coleccion de ventas.
Se descuenta la cantidad vendida del stock del producto.
Se guardan ventas.json y productos.json, porque una sola venta modifica ambas colecciones.
## Persistencia de productos, usuarios y ventas
Cada coleccion se guarda y se recupera desde su propio archivo JSON:
productos.json: conserva los productos y su stock actualizado.
usuarios.json: conserva los usuarios registrados.
ventas.json: conserva las relaciones entre usuarios y productos vendidos.
Al iniciar el programa: se cargan los tres archivos con json.load() y cada registro valido se reconstruye como un objeto (Producto, Usuario o Venta).
Despues de cada operacion:
Registrar, actualizar o eliminar un producto -> se guarda productos.json.
Registrar un usuario -> se guarda usuarios.json.
Realizar una venta -> se guardan ventas.json y productos.json (porque el stock tambien cambio).
## Manejo de excepciones
FileNotFoundError: si alguno de los tres archivos JSON todavia no existe, el programa inicia esa coleccion vacia sin detenerse.
json.JSONDecodeError: si el contenido de un archivo no es JSON valido, se avisa por consola y esa coleccion inicia vacia.
PermissionError: si no hay permisos para escribir un archivo, se avisa por consola sin detener el programa.
KeyError: si un registro guardado no tiene todas las claves esperadas, ese registro se omite y se avisa por consola.
ValueError: se usa en las validaciones propias de Producto (precio o stock invalidos) y Usuario (campos vacios), y tambien al convertir el precio, el stock o la cantidad ingresados por consola.
## NComo se probo el funcionamiento
Se registro un usuario y un producto con stock disponible.
Se realizo una venta con cantidad menor o igual al stock: la venta se registro correctamente y el stock disminuyo.
Se verifico que ventas.json y productos.json reflejaban el cambio.
Se intento vender una cantidad mayor al stock disponible: el sistema rechazo la operacion sin modificar los datos.
Se consultaron las ventas del usuario y se confirmo que aparecia la venta registrada.
Se cerro completamente el programa y se volvio a ejecutar: se confirmo que productos, usuarios y ventas se recuperaron correctamente desde sus archivos JSON.
## Instrucciones de ejecucion
Ubicarse en la carpeta que contiene restaurante_app/.
Ejecutar:
python restaurante_app/main.py
Elegir una opcion del menu (1 al 11) y seguir las instrucciones en pantalla.
## Reflexion
Separar la operacion de venta como su propia clase (Venta), en vez de solo restar stock, permite conservar el historial de lo que ocurrio: quien compro, que compro y cuanto. Esto demuestra como una coleccion no solo almacena objetos individuales, sino que tambien puede representar relaciones reales entre objetos distintos (un Usuario y un Producto). Ademas, que una sola operacion (vender) tenga que guardar mas de un archivo (ventas y productos) refuerza la importancia de mantener la logica de negocio centralizada en el servicio Restaurante, para no olvidar sincronizar los datos relacionados.