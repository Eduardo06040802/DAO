# EJERCICIO 7 - PEDIDOS DE UNA CAFETERÍA

Una cafetería registra todos los pedidos de sus clientes.  
De cada pedido se conoce:

- `numero` de identificación del pedido
- `cliente` que realizó el pedido
- `producto` que compró el cliente del pedido
- `cantidad` del producto que compró el cliente
- `precio unitario` del producto

Existen dos tipos de pedido:

- **Pedido en Local**: precio final igual a la cantidad x precio unitario
- **Pedido con Entrega**: mismo precio que el pedido en local con un recargo de $2.000

El programa deberá leer los datos desde pedidos.csv y crear los objetos correspondientes.

Se deberá desarrollar lo necesario para:

1. Informar precio de cada pedido según su tipo (aplicando polimorfismo)
2. Informar la recaudación total
3. Informar facturación total según producto vendido
4. Informar la cantidad de clientes diferentes que alguna vez han comprado

> Formato CSV: tipo,numero,cliente,producto,cantidad,precio_unitario

> La columna `tipo` del archivo CSV **solo** determina qué objeto crear.

```
Tipo 1 = local
Tipo 2 = entrega
```
