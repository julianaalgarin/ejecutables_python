class Mascota:
    def __init__(self, nombre, tipo):
        self.nombre = nombre
        self.tipo = tipo
        self.historial_visitas = []

    def agregar_visita(self, fecha, resumen):
        visita = {
            "fecha": fecha,
            "resumen": resumen
        }
        self.historial_visitas.append(visita)

    def mostrar_historial(self):
        if not self.historial_visitas:
            print(f"  {self.nombre} no tiene visitas registradas.")
        else:
            print(f"  Historial de {self.nombre} ({self.tipo}):")
            for i, visita in enumerate(self.historial_visitas, 1):
                print(f"    {i}. Fecha: {visita['fecha']} - {visita['resumen']}")


class Cliente:
    def __init__(self, nombre, telefono):
        self.nombre = nombre
        self.telefono = telefono
        self.mascotas = []

    def agregar_mascota(self, mascota):
        self.mascotas.append(mascota)

    def mostrar_info(self):
        print(f"\nCliente: {self.nombre}")
        print(f"Teléfono: {self.telefono}")
        if not self.mascotas:
            print("  No tiene mascotas registradas.")
        else:
            print("  Mascotas:")
            for mascota in self.mascotas:
                print(f"    - {mascota.nombre} ({mascota.tipo})")


class Veterinaria:
    def __init__(self):
        self.clientes = []

    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    def buscar_cliente(self, nombre):
        for cliente in self.clientes:
            if cliente.nombre.lower() == nombre.lower():
                return cliente
        return None

    def listar_clientes(self):
        if not self.clientes:
            print("\nNo hay clientes registrados.")
        else:
            print("\n=== LISTA DE CLIENTES Y MASCOTAS ===")
            for cliente in self.clientes:
                cliente.mostrar_info()

    def registrar_nuevo_cliente(self):
        print("\n=== REGISTRAR NUEVO CLIENTE ===")
        nombre = input("Nombre del cliente: ").strip()
        if not nombre:
            print("Error: El nombre no puede estar vacío.")
            return
        
        # Verificar si el cliente ya existe
        if self.buscar_cliente(nombre):
            print(f"El cliente '{nombre}' ya está registrado.")
            return
        
        telefono = input("Teléfono: ").strip()
        cliente = Cliente(nombre, telefono)
        
        # Preguntar si desea agregar mascota
        agregar = input("¿Desea agregar una mascota? (s/n): ").strip().lower()
        if agregar == 's':
            nombre_mascota = input("Nombre de la mascota: ").strip()
            tipo_mascota = input("Tipo de mascota (Perro/Gato/Otro): ").strip()
            mascota = Mascota(nombre_mascota, tipo_mascota)
            cliente.agregar_mascota(mascota)
            print(f"Mascota '{nombre_mascota}' agregada.")
        
        self.agregar_cliente(cliente)
        print(f"\n¡Cliente '{nombre}' registrado exitosamente!")

    def agregar_mascota_a_cliente(self):
        if not self.clientes:
            print("\nNo hay clientes registrados. Primero debe registrar un cliente.")
            return
        
        print("\n=== AGREGAR MASCOTA A CLIENTE ===")
        print("Clientes registrados:")
        for i, cliente in enumerate(self.clientes, 1):
            print(f"  {i}. {cliente.nombre}")
        
        try:
            seleccion = int(input("\nSeleccione el número de cliente: ").strip())
            if 1 <= seleccion <= len(self.clientes):
                cliente = self.clientes[seleccion - 1]
                
                nombre_mascota = input("Nombre de la mascota: ").strip()
                tipo_mascota = input("Tipo de mascota (Perro/Gato/Otro): ").strip()
                
                if nombre_mascota and tipo_mascota:
                    mascota = Mascota(nombre_mascota, tipo_mascota)
                    cliente.agregar_mascota(mascota)
                    print(f"\n¡Mascota '{nombre_mascota}' agregada al cliente '{cliente.nombre}'!")
                else:
                    print("Error: Debe ingresar nombre y tipo de mascota.")
            else:
                print("Número inválido.")
        except ValueError:
            print("Error: Debe ingresar un número válido.")

    def mostrar_historial_visitas(self):
        if not self.clientes:
            print("\nNo hay clientes registrados.")
            return
        
        print("\n=== HISTORIAL DE VISITAS ===")
        hay_visitas = False
        for cliente in self.clientes:
            if cliente.mascotas:
                for mascota in cliente.mascotas:
                    if mascota.historial_visitas:
                        hay_visitas = True
                        print(f"\nCliente: {cliente.nombre}")
                        mascota.mostrar_historial()
        
        if not hay_visitas:
            print("No hay visitas registradas en el sistema.")


def menu_principal():
    veterinaria = Veterinaria()
    
    # Datos de ejemplo
    cliente1 = Cliente("Juan Pérez", "555-1234")
    mascota1 = Mascota("Rex", "Perro")
    mascota1.agregar_visita("2026-01-15", "Vacunación antirrábica")
    mascota1.agregar_visita("2026-02-10", "Chequeo general")
    cliente1.agregar_mascota(mascota1)
    veterinaria.agregar_cliente(cliente1)
    
    cliente2 = Cliente("María García", "555-5678")
    mascota2 = Mascota("Misu", "Gato")
    mascota2.agregar_visita("2026-01-20", "Desparasitación")
    cliente2.agregar_mascota(mascota2)
    
    mascota3 = Mascota("Luna", "Gato")
    mascota3.agregar_visita("2026-02-05", "Control de peso")
    cliente2.agregar_mascota(mascota3)
    veterinaria.agregar_cliente(cliente2)
    
    while True:
        print("\n" + "="*40)
        print("    SISTEMA DE VETERINARIA")
        print("="*40)
        print("1. Listar clientes con sus mascotas")
        print("2. Imprimir historial de visitas")
        print("3. Registrar nuevo cliente")
        print("4. Agregar mascota a cliente")
        print("5. Salir del programa")
        print("="*40)
        
        opcion = input("Seleccione una opción: ").strip()
        
        if opcion == "1":
            veterinaria.listar_clientes()
        elif opcion == "2":
            veterinaria.mostrar_historial_visitas()
        elif opcion == "3":
            veterinaria.registrar_nuevo_cliente()
        elif opcion == "4":
            veterinaria.agregar_mascota_a_cliente()
        elif opcion == "5":
            print("\n¡Gracias por usar el sistema de veterinaria!")
            print("Hasta pronto.\n")
            break
        else:
            print("\nOpción inválida. Por favor, seleccione una opción del 1 al 5.")


if __name__ == "__main__":
    menu_principal()
