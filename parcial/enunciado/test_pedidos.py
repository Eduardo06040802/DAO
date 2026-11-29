# EJERCICIO 7 - PEDIDOS DE UNA CAFETERÍA

import pytest
from solucion import Pedido, PedidoEntrega, PedidoLocal


def test_local():
    x = PedidoLocal(1, "Ana", "Cafe", 2, 2500)
    assert isinstance(x, Pedido)
    assert x.importe_final() == pytest.approx(5000)


def test_entrega():
    x = PedidoEntrega(2, "Juan", "Cafe", 2, 2500)
    assert isinstance(x, Pedido)
    assert x.importe_final() == pytest.approx(7000)
