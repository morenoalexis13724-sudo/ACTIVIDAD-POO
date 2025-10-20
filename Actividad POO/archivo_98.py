class EstudioAnimacion_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_proyectos):
        self.nombre = nombre
        self.num_proyectos = num_proyectos

    def iniciar_animacion(self):
        print(f"El estudio de animación {self.nombre} ha iniciado {self.num_proyectos} proyectos de animación.")

    def finalizar_animacion(self):
        print(f"El estudio de animación {self.nombre} ha finalizado los proyectos.")

estudio1 = EstudioAnimacion_ELKIN_ALEXIS_MORENO_ROJAS("AnimArte", 4)
estudio2 = EstudioAnimacion_ELKIN_ALEXIS_MORENO_ROJAS("Motion Creativo", 5)

estudio1.iniciar_animacion()
estudio2.finalizar_animacion()

