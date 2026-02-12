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

    def listar_clientes(self):
        if not self.clientes:
            print("\nNo hay clientes registrados.")
        else:
            print("\n=== LISTA DE CLIENTES Y MASCOTAS ===")
            for cliente in self.clientes:
                cliente.mostrar_info()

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
        print("3. Salir del programa")
        print("="*40)
        
        opcion = input("Seleccione una opción: ").strip()
        
        if opcion == "1":
            veterinaria.listar_clientes()
        elif opcion == "2":
            veterinaria.mostrar_historial_visitas()
        elif opcion == "3":
            print("\n¡Gracias por usar el sistema de veterinaria!")
            print("Hasta pronto.\n")
            break
        else:
            print("\nOpción inválida. Por favor, seleccione 1, 2 o 3.")


if __name__ == "__main__":
    menu_principal()
