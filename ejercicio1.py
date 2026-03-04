#Creando clase 
class Libro:
    def __init__(self,titulo,autor,paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
    #Mostrar informacion de libro
    def mostrar_infromacion(self):
        print(f"Titulo del libro : {self.titulo}")
        print(f"Autor : {self.autor}")
        print(f"Paginas : {self.paginas}")
#cambiar paginas del libro
    def cambiar_paginas(self, nuevas_paginas):
        if nuevas_paginas > 0:
            self.paginas = nuevas_paginas
        else:
            print("El numero de paginas debe ser mayor que 0")
        
libro1 = Libro("EL Mata de los anhelos", "Alice Kellen", 490)

libro1.cambiar_paginas(520)

libro1.mostrar_infromacion()