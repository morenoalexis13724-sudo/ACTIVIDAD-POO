class ParqueInfantil_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_juegos):
        self.nombre = nombre
        self.num_juegos = num_juegos

    def abrir_parque(self):
        print(f"El parque infantil {self.nombre} ha abierto con {self.num_juegos} juegos disponibles.")

    def cerrar_parque(self):
        print(f"El parque infantil {self.nombre} ha cerrado por hoy.")

parque1 = ParqueInfantil_ELKIN_ALEXIS_MORENO_ROJAS("Diversión Kids", 10)
parque2 = ParqueInfantil_ELKIN_ALEXIS_MORENO_ROJAS("PequeJuegos", 8)

parque1.abrir_parque()
parque2.cerrar_parque()

