class Taller_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, tipo):
        self.nombre = nombre
        self.tipo = tipo

    def iniciar_taller(self):
        print(f"El taller {self.nombre} de tipo {self.tipo} ha iniciado.")

    def finalizar_taller(self):
        print(f"El taller {self.nombre} de tipo {self.tipo} ha finalizado.")

taller1 = Taller_ELKIN_ALEXIS_MORENO_ROJAS("Manos Creativas", "Arte")
taller2 = Taller_ELKIN_ALEXIS_MORENO_ROJAS("Tecnologia Avanzada", "Robótica")

taller1.iniciar_taller()
taller2.finalizar_taller()


