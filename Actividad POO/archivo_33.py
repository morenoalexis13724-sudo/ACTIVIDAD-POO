class Aplicacion_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, version):
        self.nombre = nombre
        self.version = version

    def abrir(self):
        print(f"La aplicación {self.nombre} versión {self.version} se ha abierto.")

    def cerrar(self):
        print(f"La aplicación {self.nombre} versión {self.version} se ha cerrado.")

app1 = Aplicacion_ELKIN_ALEXIS_MORENO_ROJAS("ChatGPT", "4.0")
app2 = Aplicacion_ELKIN_ALEXIS_MORENO_ROJAS("Spotify", "8.7")

app1.abrir()
app2.cerrar()

