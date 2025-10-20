class ParqueNatural_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, superficie):
        self.nombre = nombre
        self.superficie = superficie

    def abrir_parque(self):
        print(f"El parque natural {self.nombre} con {self.superficie} hectáreas ha abierto al público.")

    def cerrar_parque(self):
        print(f"El parque natural {self.nombre} ha cerrado por hoy.")

parque1 = ParqueNatural_ELKIN_ALEXIS_MORENO_ROJAS("Bosque Encantado", 150)
parque2 = ParqueNatural_ELKIN_ALEXIS_MORENO_ROJAS("Montaña Verde", 200)

parque1.abrir_parque()
parque2.cerrar_parque()

