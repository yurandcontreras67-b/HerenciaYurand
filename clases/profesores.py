from clases.personas import Persona

class Profesore(Persona):
    def __inf__(self):
        super().__init__()
        self.clave= ""
    
    def leerDatosProfesor(self):
        self.clave= input("Clave: ")
    
    def mostrarDatosProfesor(self):
        print(self.clave)
        