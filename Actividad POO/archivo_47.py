class AgenciaViajes_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, destino):
        self.nombre = nombre
        self.destino = destino

    def reservar_viaje(self):
        print(f"La agencia {self.nombre} ha reservado un viaje a {self.destino}.")

    def cancelar_viaje(self):
        print(f"La agencia {self.nombre} ha cancelado un viaje a {self.destino}.")

agencia1 = AgenciaViajes_ELKIN_ALEXIS_MORENO_ROJAS("ViajaFácil", "Cartagena")
agencia2 = AgenciaViajes_ELKIN_ALEXIS_MORENO_ROJAS("ExploraMundo", "Amazonas")

agencia1.reservar_viaje()
agencia2.cancelar_viaje()

