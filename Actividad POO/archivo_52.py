class EstudioMusical_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_instrumentos):
        self.nombre = nombre
        self.num_instrumentos = num_instrumentos

    def grabar(self):
        print(f"El estudio musical {self.nombre} está grabando con {self.num_instrumentos} instrumentos.")

    def mezclar(self):
        print(f"El estudio musical {self.nombre} está mezclando las pistas de audio.")

estudio1 = EstudioMusical_ELKIN_ALEXIS_MORENO_ROJAS("SoundLab", 10)
estudio2 = EstudioMusical_ELKIN_ALEXIS_MORENO_ROJAS("Beat Studio", 8)

estudio1.grabar()
estudio2.mezclar()

