class EstudioTeatro_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_actores):
        self.nombre = nombre
        self.num_actores = num_actores

    def iniciar_obra(self):
        print(f"El estudio de teatro {self.nombre} ha iniciado la obra con {self.num_actores} actores.")

    def finalizar_obra(self):
        print(f"El estudio de teatro {self.nombre} ha finalizado la obra.")

estudio1 = EstudioTeatro_ELKIN_ALEXIS_MORENO_ROJAS("Escena Viva", 12)
estudio2 = EstudioTeatro_ELKIN_ALEXIS_MORENO_ROJAS("Teatro Estrella", 15)

estudio1.iniciar_obra()
estudio2.finalizar_obra()

