class Zoologico_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_animales):
        self.nombre = nombre
        self.num_animales = num_animales

    def abrir(self):
        print(f"El zoológico {self.nombre} con {self.num_animales} animales está abierto al público.")

    def alimentar_animales(self):
        print(f"El zoológico {self.nombre} está alimentando a sus {self.num_animales} animales.")

zoo1 = Zoologico_ELKIN_ALEXIS_MORENO_ROJAS("Safari Park", 120)
zoo2 = Zoologico_ELKIN_ALEXIS_MORENO_ROJAS("Jungla Urbana", 85)

zoo1.abrir()
zoo2.alimentar_animales()

