class Lampara_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, color, potencia):
        self.color = color
        self.potencia = potencia

    def encender(self):
        print(f"La lámpara de color {self.color} y {self.potencia}W está encendida.")

    def apagar(self):
        print(f"La lámpara de color {self.color} y {self.potencia}W está apagada.")

lampara1 = Lampara_ELKIN_ALEXIS_MORENO_ROJAS("Blanca", 60)
lampara2 = Lampara_ELKIN_ALEXIS_MORENO_ROJAS("Amarilla", 40)

lampara1.encender()
lampara2.apagar()


