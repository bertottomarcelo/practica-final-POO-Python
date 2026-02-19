class Cliente:
    def __init__(self, nombre, direccion, telefono):
        self.nombre= nombre
        self.direccion= direccion
        self.telefono= telefono
        self.hsitorial_compras= [] #arreglo vacío

    def actuaclizar_informacion (self, direccion=None, telefono=None):
        if direccion:
            self.direccion = direccion
        if telefono:
            self.telefono = telefono

    def registrar_compra(self, compra):
        self.hsitorial_compras.append(compra)


    def mostrar_informacion(self):
        return f"Nombre:{self.nombre},Dirección: {self.direccion}, Teléfono: {self.telefono}"
        