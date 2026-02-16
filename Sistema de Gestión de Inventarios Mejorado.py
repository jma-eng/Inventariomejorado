import os

# ================= COLORES ANSI (NO SE REPITEN) =================
RESET     = "\033[0m"
ROJO      = "\033[91m"
VERDE     = "\033[92m"
AMARILLO  = "\033[93m"
AZUL      = "\033[94m"
MORADO    = "\033[95m"
CIAN      = "\033[96m"
NEGRITA   = "\033[1m"

# ================= CLASE PRODUCTO =================
class Producto:
    def __init__(self, codigo, nombre, cantidad, precio):
        self.codigo = codigo
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def __str__(self):
        return f"{self.codigo}|{self.nombre}|{self.cantidad}|{self.precio}"

# ================= CLASE INVENTARIO =================
class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = {}
        self.cargar()

    def cargar(self):
        if not os.path.exists(self.archivo):
            open(self.archivo, "w").close()
            print(f"{AMARILLO}[INFO]{RESET} Archivo creado automáticamente.")
            return

        try:
            with open(self.archivo, "r") as f:
                for linea in f:
                    partes = linea.strip().split("|")
                    if len(partes) == 4:
                        c, n, cant, p = partes
                        self.productos[c] = Producto(c, n, int(cant), float(p))
            print(f"{VERDE}[INFO]{RESET} Inventario cargado correctamente.")
        except Exception as e:
            print(f"{ROJO}[ERROR]{RESET} Error al leer archivo: {e}")

    def guardar(self):
        try:
            with open(self.archivo, "w") as f:
                for p in self.productos.values():
                    f.write(str(p) + "\n")
        except PermissionError:
            print(f"{ROJO}[ERROR]{RESET} Sin permisos de escritura.")

    def agregar(self, p):
        if p.codigo in self.productos:
            print(f"{ROJO}[ERROR]{RESET} Código duplicado. No se agregó.")
            return
        self.productos[p.codigo] = p
        self.guardar()
        print(f"{VERDE}[OK]{RESET} Producto agregado correctamente.")

    def eliminar(self, codigo):
        if codigo not in self.productos:
            print(f"{ROJO}[ERROR]{RESET} Código no encontrado.")
            return
        del self.productos[codigo]
        self.guardar()
        print(f"{AMARILLO}[OK]{RESET} Producto eliminado.")

    def mostrar(self):
        if not self.productos:
            print(f"{AMARILLO}[INFO]{RESET} Inventario vacío.")
            return
        print(f"\n{CIAN}{NEGRITA}--- INVENTARIO ---{RESET}")
        for p in self.productos.values():
            print(f"{AZUL}Código:{RESET} {p.codigo} | "
                  f"{VERDE}Nombre:{RESET} {p.nombre} | "
                  f"{AMARILLO}Cantidad:{RESET} {p.cantidad} | "
                  f"{MORADO}Precio:{RESET} ${p.precio}")
        print(f"{CIAN}{NEGRITA}-------------------{RESET}\n")

# ================= MENÚ CON COLORES ÚNICOS =================
def menu():
    inv = Inventario()
    while True:
        print(f"""
{NEGRITA}{CIAN}===== MENÚ DE INVENTARIO ====={RESET}
{VERDE}1.{RESET} Agregar producto
{AMARILLO}2.{RESET} Eliminar producto
{AZUL}3.{RESET} Mostrar inventario
{MORADO}4.{RESET} Salir
""")

        opcion = input(f"{NEGRITA}Seleccione una opción: {RESET}")

        if opcion == "1":
            print(f"{VERDE}>> AGREGAR PRODUCTO{RESET}")
            codigo = input("Código: ")
            nombre = input("Nombre: ")
            cantidad = int(input("Cantidad: "))
            precio = float(input("Precio: "))
            inv.agregar(Producto(codigo, nombre, cantidad, precio))

        elif opcion == "2":
            print(f"{AMARILLO}>> ELIMINAR PRODUCTO{RESET}")
            codigo = input("Código a eliminar: ")
            inv.eliminar(codigo)

        elif opcion == "3":
            print(f"{AZUL}>> MOSTRAR INVENTARIO{RESET}")
            inv.mostrar()

        elif opcion == "4":
            print(f"{MORADO}Saliendo del sistema...{RESET}")
            break

        else:
            print(f"{ROJO}[ERROR]{RESET} Opción inválida.")

# ================= EJECUCIÓN =================
if __name__ == "__main__":
    menu()
