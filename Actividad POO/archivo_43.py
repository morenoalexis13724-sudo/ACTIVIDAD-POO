class Festival_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, ciudad):
        self.nombre = nombre
        self.ciudad = ciudad

    def iniciar(self):
        print(f"El festival {self.nombre} ha comenzado en {self.ciudad}.")

    def finalizar(self):
        print(f"El festival {self.nombre} ha finalizado en {self.ciudad}.")

festival1 = Festival_ELKIN_ALEXIS_MORENO_ROJAS("Festival de Jazz", "Medellín")
festival2 = Festival_ELKIN_ALEXIS_MORENO_ROJAS("Festival de Cine", "Bogotá")

festival1.iniciar()
festival2.finalizar()

