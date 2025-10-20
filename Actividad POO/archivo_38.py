class Satelite_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, orbita):
        self.nombre = nombre
        self.orbita = orbita

    def lanzar(self):
        print(f"El satélite {self.nombre} ha sido lanzado y está en órbita {self.orbita}.")

    def transmitir_datos(self):
        print(f"El satélite {self.nombre} está transmitiendo datos desde la órbita {self.orbita}.")

satelite1 = Satelite_ELKIN_ALEXIS_MORENO_ROJAS("Hubble", "baja terrestre")
satelite2 = Satelite_ELKIN_ALEXIS_MORENO_ROJAS("James Webb", "L2")

satelite1.lanzar()
satelite2.transmitir_datos()

