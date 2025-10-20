class EstudioFotografiaAerea_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_drones):
        self.nombre = nombre
        self.num_drones = num_drones

    def volar_drones(self):
        print(f"El estudio {self.nombre} está volando {self.num_drones} drones para tomar fotos aéreas.")

    def aterrizar_drones(self):
        print(f"El estudio {self.nombre} ha aterrizado todos los drones.")

estudio1 = EstudioFotografiaAerea_ELKIN_ALEXIS_MORENO_ROJAS("SkyShots", 5)
estudio2 = EstudioFotografiaAerea_ELKIN_ALEXIS_MORENO_ROJAS("AeroPics", 8)

estudio1.volar_drones()
estudio2.aterrizar_drones()

