class Computador_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, marca, procesador):
        self.marca = marca
        self.procesador = procesador

    def encender(self):
        print(f"El computador {self.marca} con procesador {self.procesador} se está encendiendo.")

    def apagar(self):
        print(f"El computador {self.marca} con procesador {self.procesador} se ha apagado.")

pc1 = Computador_ELKIN_ALEXIS_MORENO_ROJAS("HP", "Intel i5")
pc2 = Computador_ELKIN_ALEXIS_MORENO_ROJAS("Lenovo", "Ryzen 7")

pc1.encender()
pc2.apagar()

