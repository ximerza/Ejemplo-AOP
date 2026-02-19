usuario_autenticado = True

class Banco:

    def __init__(self):
        self.saldo = 0

    def depositar(self, cantidad):
        print("Iniciando depósito")

        if not usuario_autenticado:
            print("Usuario no autenticado\n")
            return

        try:
            if cantidad <= 0:
                raise ValueError("Cantidad inválida")

            self.saldo += cantidad
            print(f"Depósito exitoso. Saldo actual: {self.saldo}")

        except Exception as e:
            print(f"{e}")

        print(" Fin depósito\n")


    def retirar(self, cantidad):
        print("Iniciando retiro")

        if not usuario_autenticado:
            print("Usuario no autenticado\n")
            return

        try:
            if cantidad > self.saldo:
                raise ValueError("Fondos insuficientes")

            self.saldo -= cantidad
            print(f"Retiro exitoso. Saldo actual: {self.saldo}")

        except Exception as e:
            print(f"{e}")

        print("Fin retiro\n")


if __name__ == "__main__":
    banco = Banco()

    banco.depositar(1000)
    banco.retirar(500)
    banco.retirar(2000)  
