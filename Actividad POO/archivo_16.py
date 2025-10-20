class Moto_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, marca, cilindraje):
        self.marca = marca
        self.cilindraje = cilindraje

    def arrancar(self):
        print(f"La moto {self.marca} de {self.cilindraje} cc está arrancando.")

    def detener(self):
        print(f"La moto {self.marca} de {self.cilindraje} cc se ha detenido.")

moto1 = Moto_ELKIN_ALEXIS_MORENO_ROJAS("Yamaha", 150)
moto2 = Moto_ELKIN_ALEXIS_MORENO_ROJAS("Honda", 125)

moto1.arrancar()
moto2.detener()
