class CentroCultural_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_eventos):
        self.nombre = nombre
        self.num_eventos = num_eventos

    def iniciar_evento(self):
        print(f"El centro cultural {self.nombre} ha iniciado {self.num_eventos} eventos culturales.")

    def finalizar_evento(self):
        print(f"El centro cultural {self.nombre} ha finalizado los eventos.")

centro1 = CentroCultural_ELKIN_ALEXIS_MORENO_ROJAS("Cultura Viva", 3)
centro2 = CentroCultural_ELKIN_ALEXIS_MORENO_ROJAS("Arte y Tradición", 5)

centro1.iniciar_evento()
centro2.finalizar_evento()

