class EstudioFotografia_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_camaras):
        self.nombre = nombre
        self.num_camaras = num_camaras

    def tomar_foto(self):
        print(f"El estudio {self.nombre} está tomando fotos con {self.num_camaras} cámaras.")

    def revelar_fotos(self):
        print(f"El estudio {self.nombre} está revelando las fotos tomadas.")

estudio1 = EstudioFotografia_ELKIN_ALEXIS_MORENO_ROJAS("ClickPerfecto", 5)
estudio2 = EstudioFotografia_ELKIN_ALEXIS_MORENO_ROJAS("FotoArte", 3)

estudio1.tomar_foto()
estudio2.revelar_fotos()

