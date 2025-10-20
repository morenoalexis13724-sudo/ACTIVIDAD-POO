class CentroAstronomia_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_telescopios):
        self.nombre = nombre
        self.num_telescopios = num_telescopios

    def iniciar_observacion(self):
        print(f"El centro de astronomía {self.nombre} ha iniciado observación con {self.num_telescopios} telescopios.")

    def finalizar_observacion(self):
        print(f"El centro de astronomía {self.nombre} ha finalizado la observación.")

centro1 = CentroAstronomia_ELKIN_ALEXIS_MORENO_ROJAS("AstroVision", 5)
centro2 = CentroAstronomia_ELKIN_ALEXIS_MORENO_ROJAS("Estrellas Futuras", 7)

centro1.iniciar_observacion()
centro2.finalizar_observacion()

