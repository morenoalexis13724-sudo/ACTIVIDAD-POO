class Bicicleta_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, marca, color):
        self.marca = marca
        self.color = color

    def pedalear(self):
        print(f"La bicicleta {self.marca} de color {self.color} está pedaleando.")

    def frenar(self):
        print(f"La bicicleta {self.marca} de color {self.color} ha frenado.")

bici1 = Bicicleta_ELKIN_ALEXIS_MORENO_ROJAS("GW", "Roja")
bici2 = Bicicleta_ELKIN_ALEXIS_MORENO_ROJAS("Trek", "Azul")

bici1.pedalear()
bici2.frenar()

