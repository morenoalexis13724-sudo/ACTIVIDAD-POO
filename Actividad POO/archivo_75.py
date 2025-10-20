class GranjaAcuatica_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_peces):
        self.nombre = nombre
        self.num_peces = num_peces

    def alimentar_peces(self):
        print(f"La granja acuática {self.nombre} está alimentando {self.num_peces} peces.")

    def cosechar_peces(self):
        print(f"La granja acuática {self.nombre} ha cosechado {self.num_peces} peces.")

granja1 = GranjaAcuatica_ELKIN_ALEXIS_MORENO_ROJAS("AquaFarm", 500)
granja2 = GranjaAcuatica_ELKIN_ALEXIS_MORENO_ROJAS("Pez Feliz", 300)

granja1.alimentar_peces()
granja2.cosechar_peces()

