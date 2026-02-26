from clases.alumnos import Alumnos
from clases.profesores import Profesore

class Exalumno(Alumnos,Profesore):
    
    def __init__(self):
        super().__init__()
        self.titulo= ""
    
    def leerDatosExalumno(self):
        self.titulo= input("Titulo: ")
    
    def mostrarDatosExalumnos(self):
        print(self.titulo)
        