
# Clase Tarjeta
class Tarjeta:

    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo

    def pagar(self, cantidad):
        if self.saldo - cantidad < 0:
            raise Exception("No hay saldo suficiente en la tarjeta")
        self.saldo -= cantidad

    def recibir_ingreso(self, cantidad):
        self.saldo += cantidad


# Clase TarjetaCredito que hereda de Tarjeta
class TarjetaCredito(Tarjeta):

    def __init__(self, titular, saldo=0, deuda_acumulada=0, limite_credito=1000):
        super().__init__(titular, saldo)
        self.deuda_acumulada = deuda_acumulada
        self.limite_credito = limite_credito

    def posponer_pago(self, cantidad):
        if self.deuda_acumulada + cantidad > self.limite_credito:
            raise Exception("Se ha superado el límite de crédito")
        self.deuda_acumulada += cantidad

    def pagar_deudas(self):
        if self.saldo < self.deuda_acumulada:
            raise Exception("No hay saldo suficiente para pagar las deudas")

        self.saldo -= self.deuda_acumulada
        self.deuda_acumulada = 0


# Programa principal

# Crear una tarjeta normal
tarjeta = Tarjeta("Juan", 100)

# Realizar operaciones con la tarjeta
tarjeta.pagar(30)
tarjeta.recibir_ingreso(50)

print("Tarjeta normal:")
print("Titular:", tarjeta.titular)
print("Saldo:", tarjeta.saldo)

print()

# Crear una tarjeta de crédito
tarjeta_credito = TarjetaCredito("Pedro", 200, 0, 500)

# Posponer pagos
tarjeta_credito.posponer_pago(150)
tarjeta_credito.posponer_pago(100)

print("Tarjeta de crédito:")
print("Titular:", tarjeta_credito.titular)
print("Saldo:", tarjeta_credito.saldo)
print("Deuda acumulada:", tarjeta_credito.deuda_acumulada)

# Pagar las deudas
tarjeta_credito.pagar_deudas()

print()
print("Después de pagar las deudas:")
print("Saldo:", tarjeta_credito.saldo)
print("Deuda acumulada:", tarjeta_credito.deuda_acumulada)
