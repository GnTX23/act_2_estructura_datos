import queue

TIPOS_PRIORITARIOS = {"adulto mayor", "embarazada", "discapacidad"}

class Banco:
    def __init__(self):
        self.cola = queue.PriorityQueue()
        self.turno = 1

    def agregar_cliente(self, nombre, tipo):
        # Prioridad 0 = prioritario, 1 = normal
        prioridad = 0 if tipo in TIPOS_PRIORITARIOS else 1

        cliente = (prioridad, self.turno, {"nombre": nombre, "tipo": tipo, "turno": self.turno})
        self.cola.put(cliente)

        etiqueta = "PRIORITARIO" if prioridad == 0 else "Normal"
        print(f"Cliente [{etiqueta}] agregado: {nombre} | Turno {self.turno}")
        self.turno += 1

    def atender_cliente(self):
        if not self.cola.empty():
            _, _, cliente = self.cola.get()
            print(f"Atendiendo a {cliente['nombre']} (Turno {cliente['turno']} - {cliente['tipo']})")
        else:
            print("No hay clientes en espera.")

    def mostrar_cola(self):
        # PriorityQueue no es iterable,copia su contenido
        elementos = list(self.cola.queue)
        if not elementos:
            print("No hay clientes en la cola.")
            return

        print("\nCola actual:")
        for i, (prioridad, _, cliente) in enumerate(sorted(elementos), 1):
            etiqueta = "PRIORITARIO" if prioridad == 0 else "Normal"
            print(f"{i}. Turno {cliente['turno']} - {cliente['nombre']} ({cliente['tipo']}) [{etiqueta}]")


def main():
    banco = Banco()
    while True:
        print("\n--- Banco - Menú ---")
        print("1) Agregar cliente")
        print("2) Atender cliente")
        print("3) Mostrar cola")
        print("4) Salir")
        opcion = input("Elija una opción: ").strip()

        if opcion == "1":
            nombre = input("Nombre: ").strip()
            tipo = input("Tipo (normal/adulto mayor/embarazada/discapacidad): ").strip().lower()
            if tipo not in {"normal", "adulto mayor", "embarazada", "discapacidad"}:
                print("Tipo no válido, se usará 'normal'.")
                tipo = "normal"
            banco.agregar_cliente(nombre, tipo)
        elif opcion == "2":
            banco.atender_cliente()
        elif opcion == "3":
            banco.mostrar_cola()
        elif opcion == "4":
            print("Saliendo.")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()