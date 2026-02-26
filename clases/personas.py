class Persona(object):
    
    def __inf__(self):
        self.nombre= " "
        self.apellido= " "
    
    def leerDatosPersona(self):
        self.nombre= input("Nombre: ")
        self.apellido= input("Apellidos: ")
        
    def mostrarDatosPersona(self):
        print(self.nombre, self.apellido)