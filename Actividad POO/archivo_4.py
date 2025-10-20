class Celular_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def encender(self):
        print(f"El celular {self.marca} {self.modelo} se está encendiendo.")

    def apagar(self):
        print(f"El celular {self.marca} {self.modelo} se ha apagado.")

celular1 = Celular_ELKIN_ALEXIS_MORENO_ROJAS("Samsung", "A54")
celular2 = Celular_ELKIN_ALEXIS_MORENO_ROJAS("iPhone", "14 Pro")

celular1.encender()
celular2.apagar()

