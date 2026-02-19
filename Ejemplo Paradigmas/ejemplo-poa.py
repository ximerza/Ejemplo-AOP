usuario_autenticado = True


def autenticacion_aspect(func):
    def wrapper(*args, **kwargs):
        if not usuario_autenticado:
            print("Usuario no autenticado\n")
            return
        return func(*args, **kwargs)
    return wrapper




def logging_aspect(func):
    def wrapper(*args, **kwargs):
        print(f"Iniciando {func.__name__}")
        resultado = func(*args, **kwargs)
        print(f"Fin {func.__name__}\n")
        return resultado
    return wrapper




def manejo_errores_aspect(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            print(f"{e}\n")
    return wrapper




class Banco:

    def __init__(self):
        self.saldo = 0

    @autenticacion_aspect
    @manejo_errores_aspect
    @logging_aspect
    def depositar(self, cantidad):
        if cantidad <= 0:
            raise ValueError("Cantidad inválida")
        self.saldo += cantidad
        print(f"Depósito exitoso. Saldo actual: {self.saldo}")

    @autenticacion_aspect
    @manejo_errores_aspect
    @logging_aspect
    def retirar(self, cantidad):
        if cantidad > self.saldo:
            raise ValueError("Fondos insuficientes")
        self.saldo -= cantidad
        print(f"Retiro exitoso. Saldo actual: {self.saldo}")



if __name__ == "__main__":
    banco = Banco()

    banco.depositar(1000)
    banco.retirar(500)
    banco.retirar(2000)  
