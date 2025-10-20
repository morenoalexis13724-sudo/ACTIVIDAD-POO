class Televisor_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, marca, pulgadas):
        self.marca = marca
        self.pulgadas = pulgadas

    def encender(self):
        print(f"El televisor {self.marca} de {self.pulgadas} pulgadas se ha encendido.")

    def apagar(self):
        print(f"El televisor {self.marca} de {self.pulgadas} pulgadas se ha apagado.")

tv1 = Televisor_ELKIN_ALEXIS_MORENO_ROJAS("LG", 55)
tv2 = Televisor_ELKIN_ALEXIS_MORENO_ROJAS("Samsung", 65)

tv1.encender()
tv2.apagar()

