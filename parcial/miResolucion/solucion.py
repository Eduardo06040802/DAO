class Cafeteria:
    def __init__(self):
        self.pedidos = []

    def cargar_pedido(self, pedido):
        self.pedidos.append(pedido)

    def recaudacion_total(self):
        total = 0

        for pedido in self.pedidos:
            total += pedido.precio()

        return total

    #def facturacion_total(self):
        #    producto = []
        #   mayor = 0

        #  for linea in self.pedidos:
        #       if mayor < linea.producto:
        #          mayor = linea.producto

        #   for linea in mayor:
    #       if linea.producto ==

    def clientes_diferentes(self):
        clientes = []
        contador = 0

        for pedido in self.pedidos:
            if pedido.cliente not in clientes:
                contador += 1
                clientes.append(pedido.cliente)
        return contador

class Pedido:
    def __init__(self, numero, cliente, producto, cantidad, precio_unitario):
        self.numero = numero
        self.cliente = cliente
        self.producto = producto
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario

class PedidoLocal(Pedido):
    def __int__(self, numero, cliente, producto, cantidad, precio_unitario):
        super().__init__(numero, cliente, producto, cantidad, precio_unitario)

    def importe_final(self):
        return (self.cantidad * self.precio_unitario)

class PedidoEntrega(Pedido):
    def __int__(self, numero, cliente, producto, cantidad, precio_unitario):
        super().__init__(numero, cliente, producto, cantidad, precio_unitario)

    def importe_final(self):
        return (self.cantidad * self.precio_unitario) + 2000

def agregar_pedido(self):
    cafeteria = Cafeteria()

    archivo = open("pedidos.csv", "r")

    archivo.readline()

    for linea in self.archivo:
        datos = linea.scrip().split(",")

        tipo = int(datos[0])
        numero = int(datos[1])
        cliente = datos[2]
        producto = datos[3]
        cantidad = int(datos[4])
        precio_unitario = int(datos[5])

        if tipo == 1:
            pedido = PedidoLocal(numero, cliente, producto, cantidad, precio_unitario)
        else:
            pedido = PedidoEntrega(numero, cliente, producto, cantidad, precio_unitario)

        self.cargar_pedido().append(pedido)

        archivo.close()
        return cafeteria

if __name__ == '__main__':
    main()

    pedido = agregar_pedido()
    print(pedido.recaudacion_total())
    print(pedido.clientes_diferentes())



