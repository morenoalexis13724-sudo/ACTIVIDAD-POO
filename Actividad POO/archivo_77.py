class ZoologicoVirtual_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_animales):
        self.nombre = nombre
        self.num_animales = num_animales

    def mostrar_animales(self):
        print(f"El zoológico virtual {self.nombre} está mostrando {self.num_animales} animales.")

    def cerrar_zoologico(self):
        print(f"El zoológico virtual {self.nombre} ha cerrado la exhibición.")

zoo1 = ZoologicoVirtual_ELKIN_ALEXIS_MORENO_ROJAS("ZooOnline", 80)
zoo2 = ZoologicoVirtual_ELKIN_ALEXIS_MORENO_ROJAS("Animales360", 60)

zoo1.mostrar_animales()
zoo2.cerrar_zoologico()

