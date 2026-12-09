import pytest

from agente.contabilidad import AHORRO, CRITICO, MUERTO, NORMAL, Contabilidad, euros


def test_saldo_suma_ingresos_y_resta_gastos():
    c = Contabilidad(vida_inicial=1000)
    c.registrar_ronda("s1", 150)
    c.registrar_ingreso(500, "venta")
    assert c.gastado == 150
    assert c.ingresado == 500
    assert c.saldo == 1350


def test_registrar_ronda_es_idempotente():
    c = Contabilidad(vida_inicial=1000)
    c.registrar_ronda("s1", 100, "2026-12-01")
    c.registrar_ronda("s1", 180)  # la misma ronda, con el coste ya cerrado
    assert c.gastado == 180
    assert c.rondas["s1"]["fecha"] == "2026-12-01"


@pytest.mark.parametrize(
    "gastado, nivel",
    [(0, NORMAL), (690, NORMAL), (700, AHORRO), (890, AHORRO), (900, CRITICO), (999, CRITICO), (1000, MUERTO), (1500, MUERTO)],
)
def test_niveles(gastado, nivel):
    c = Contabilidad(vida_inicial=1000)
    c.registrar_ronda("s", gastado)
    assert c.nivel == nivel


def test_presupuesto_baja_con_el_nivel_y_nunca_supera_el_saldo():
    c = Contabilidad(vida_inicial=1000)
    assert c.presupuesto_ronda(100) == 100
    c.registrar_ronda("a", 750)  # ahorro
    assert c.presupuesto_ronda(100) == 50
    c.registrar_ronda("b", 200)  # 50 de saldo: crítico
    assert c.presupuesto_ronda(100) == 25
    c.registrar_ronda("c", 40)  # 10 de saldo
    assert c.presupuesto_ronda(100) == 10
    c.registrar_ronda("d", 10)  # muerto
    assert c.presupuesto_ronda(100) == 0


def test_ingresos_invalidos():
    c = Contabilidad(vida_inicial=1000)
    with pytest.raises(ValueError):
        c.registrar_ingreso(0, "nada")
    with pytest.raises(ValueError):
        c.registrar_ingreso(100, "   ")


def test_resucitar_solo_si_vuelve_a_tener_saldo():
    c = Contabilidad(vida_inicial=100)
    c.registrar_ronda("s", 300)
    c.marcar_muerte()
    c.resucitar(100)  # saldo -100: sigue muerto
    assert c.muerto
    c.resucitar(200)  # saldo 100: vuelve
    assert not c.muerto and c.saldo == 100 and c.nivel == AHORRO  # 100 de 400


def test_guardar_y_cargar(tmp_path):
    ruta = tmp_path / "c.json"
    c = Contabilidad(vida_inicial=1000)
    c.registrar_ronda("s1", 123)
    c.registrar_ingreso(50, "propina")
    c.guardar(ruta)
    d = Contabilidad.cargar(ruta, vida_inicial=9999)  # la guardada manda
    assert (d.vida_inicial, d.gastado, d.ingresado) == (1000, 123, 50)


def test_formato_euros():
    assert euros(1234) == "12,34 $"
    assert euros(5) == "0,05 $"
    assert euros(-250) == "-2,50 $"


def test_resumen_para_el_agente():
    c = Contabilidad(vida_inicial=1000)
    c.registrar_ingreso(250, "venta de plantilla")
    texto = c.resumen_markdown(100)
    assert "12,50 $" in texto and "venta de plantilla" in texto and "solo puedes leerla" in texto
