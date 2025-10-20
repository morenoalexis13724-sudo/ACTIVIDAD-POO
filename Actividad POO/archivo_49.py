class ParqueDiversiones_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_atracciones):
        self.nombre = nombre
        self.num_atracciones = num_atracciones

    def abrir_parque(self):
        print(f"El parque de diversiones {self.nombre} con {self.num_atracciones} atracciones está abierto.")

    def cerrar_parque(self):
        print(f"El parque de diversiones {self.nombre} ha cerrado por hoy.")

parque1 = ParqueDiversiones_ELKIN_ALEXIS_MORENO_ROJAS("FunLand", 12)
parque2 = ParqueDiversiones_ELKIN_ALEXIS_MORENO_ROJAS("Adventure Park", 8)

parque1.abrir_parque()
parque2.cerrar_parque()

