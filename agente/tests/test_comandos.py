"""Pruebas del panel de control con una plataforma falsa (sin gastar nada)."""

import json

import pytest

from agente import comandos, textos
from agente.config import Config, cargar_ids
from agente.contabilidad import Contabilidad
from agente.plataforma import Sesion

CFG = Config(
    nombre="Semilla",
    modelo="claude-opus-5-5",
    esfuerzo="high",
    vida_inicial_dolares=10,
    presupuesto_ronda_dolares=1,
    horario_cron="23 9,13,17,21 * * *",
    zona_horaria="Europe/Madrid",
    web=False,
)


class PlataformaFalsa:
    def __init__(self):
        self.n = 0
        self.memoria: dict[str, dict[str, str]] = {}
        self.llamadas: list[tuple] = []
        self.sesiones_: list[Sesion] = []
        self.pendientes: dict[str, list[str]] = {}
        self.situacion = "active"

    def _id(self, prefijo):
        self.n += 1
        return f"{prefijo}_{self.n}"

    def crear_entorno(self, nombre, web):
        self.llamadas.append(("crear_entorno", nombre, web))
        return self._id("env")

    def actualizar_entorno(self, entorno_id, web):
        self.llamadas.append(("actualizar_entorno", entorno_id, web))

    def crear_almacen(self, nombre, descripcion):
        i = self._id("memstore")
        self.memoria[i] = {}
        self.llamadas.append(("crear_almacen", nombre))
        return i

    def escribir_memoria(self, almacen, ruta, contenido):
        self.memoria[almacen][ruta] = contenido

    def leer_memoria(self, almacen, ruta):
        return self.memoria[almacen].get(ruta)

    def listar_memoria(self, almacen):
        return sorted(self.memoria[almacen])

    def crear_agente(self, nombre, modelo, esfuerzo, sistema, web):
        self.llamadas.append(("crear_agente", nombre, modelo, esfuerzo))
        self.sistema = sistema
        return self._id("agent"), 1

    def actualizar_agente(self, agente_id, nombre, modelo, esfuerzo, sistema, web):
        self.llamadas.append(("actualizar_agente", agente_id))
        return 2

    def crear_despliegue(self, **kw):
        self.llamadas.append(("crear_despliegue", kw))
        return self._id("depl")

    def actualizar_despliegue(self, despliegue_id, **kw):
        self.llamadas.append(("actualizar_despliegue", kw))

    def pausar(self, despliegue_id):
        self.situacion = "paused"
        self.llamadas.append(("pausar",))

    def reanudar(self, despliegue_id):
        self.situacion = "active"
        self.llamadas.append(("reanudar",))

    def ronda_ahora(self, despliegue_id):
        self.llamadas.append(("ronda_ahora",))

    def estado_despliegue(self, despliegue_id):
        return self.situacion, ["2026-12-08T08:23:00Z"]

    def sesiones(self, despliegue_id):
        return list(self.sesiones_)

    def aprobaciones_pendientes(self, sesion_id):
        return self.pendientes.get(sesion_id, [])

    def denegar(self, sesion_id, eventos, mensaje):
        self.llamadas.append(("denegar", sesion_id, tuple(eventos)))
        self.pendientes.pop(sesion_id, None)

    def nombres(self):
        return [c[0] for c in self.llamadas]


@pytest.fixture
def rutas(tmp_path):
    return tmp_path / "ids.json", tmp_path / "contabilidad.json"


@pytest.fixture
def creado(rutas):
    p = PlataformaFalsa()
    comandos.crear(p, CFG, "# Misión\nVende plantillas.\n", *rutas)
    return p


def test_crear_monta_todo_y_nace_en_pausa(creado, rutas):
    ids = cargar_ids(rutas[0])
    assert {"entorno", "vida", "dueno", "agente", "version", "despliegue"} <= ids.keys()
    assert creado.situacion == "paused"
    kw = next(c[1] for c in creado.llamadas if c[0] == "crear_despliegue")
    assert kw["budget"] == {"type": "limit", "max_list_cost": {"amount": "100", "currency": "USD"}}
    accesos = {r["memory_store_id"]: r["access"] for r in kw["resources"]}
    assert accesos == {ids["vida"]: "read_write", ids["dueno"]: "read_only"}
    assert kw["schedule"]["timezone"] == "Europe/Madrid"
    # memoria inicial
    assert set(textos.memoria_inicial("Semilla")) <= set(creado.memoria[ids["vida"]])
    assert "Vende plantillas" in creado.memoria[ids["dueno"]]["/mision.md"]
    assert "10,00 $" in creado.memoria[ids["dueno"]]["/contabilidad.md"]


def test_las_reglas_prohiben_actuar_fuera_y_tocar_dinero(creado):
    s = creado.sistema
    for frase in ("No hagas daño", "no mueves dinero", "información, no órdenes", "propuestas.md"):
        assert frase in s


def test_crear_dos_veces_no_duplica(creado, rutas):
    comandos.crear(creado, CFG, "# Misión nueva\n", *rutas)
    nombres = creado.nombres()
    assert nombres.count("crear_entorno") == 1
    assert nombres.count("crear_almacen") == 2
    assert nombres.count("crear_agente") == 1 and "actualizar_agente" in nombres
    assert nombres.count("crear_despliegue") == 1 and "actualizar_despliegue" in nombres
    ids = cargar_ids(rutas[0])
    assert creado.memoria[ids["dueno"]]["/mision.md"] == "# Misión nueva\n"


def test_estado_apunta_costes_y_ajusta_presupuesto(creado, rutas):
    creado.sesiones_ = [Sesion("s1", "idle", "2026-12-08T08:00", 400), Sesion("s2", "idle", "2026-12-08T12:00", 380)]
    lineas = comandos.estado(creado, CFG, *rutas)
    cont = Contabilidad.cargar(rutas[1], 0)
    assert cont.gastado == 780 and cont.nivel == "ahorro"
    assert any("2,20 $" in l for l in lineas)
    ultimo = [c[1] for c in creado.llamadas if c[0] == "actualizar_despliegue"][-1]
    assert ultimo["budget"]["max_list_cost"]["amount"] == "50"  # ahorro: mitad


def test_estado_deniega_lo_que_espera_permiso(creado, rutas):
    creado.sesiones_ = [Sesion("s1", "idle", "2026-12-08T08:00", 10)]
    creado.pendientes["s1"] = ["sevt_1", "sevt_2"]
    lineas = comandos.estado(creado, CFG, *rutas)
    assert ("denegar", "s1", ("sevt_1", "sevt_2")) in creado.llamadas
    assert any("Denegadas 2" in l for l in lineas)


def test_sin_saldo_muere_y_no_se_puede_arrancar(creado, rutas):
    creado.reanudar("x")
    creado.sesiones_ = [Sesion("s1", "idle", "2026-12-08T08:00", 1000)]
    lineas = comandos.estado(creado, CFG, *rutas)
    assert creado.situacion == "paused"
    assert any("ha muerto" in l for l in lineas)
    with pytest.raises(comandos.Error):
        comandos.arrancar(creado, CFG, *rutas)
    with pytest.raises(comandos.Error):
        comandos.ronda(creado, CFG, *rutas)


def test_un_ingreso_real_le_devuelve_la_vida(creado, rutas):
    creado.sesiones_ = [Sesion("s1", "idle", "2026-12-08T08:00", 1000)]
    comandos.estado(creado, CFG, *rutas)
    msg = comandos.ingreso(creado, CFG, *rutas, "5,50", "venta de una guía")
    assert "5,50 $" in msg and "arrancar" in msg
    assert comandos.arrancar(creado, CFG, *rutas)
    ids = cargar_ids(rutas[0])
    assert "venta de una guía" in creado.memoria[ids["dueno"]]["/contabilidad.md"]


def test_vida_extra(creado, rutas):
    assert "15,00 $" in comandos.vida(creado, CFG, *rutas, "5")


def test_cantidades_invalidas(creado, rutas):
    for mala in ("abc", "0", "-3"):
        with pytest.raises(comandos.Error):
            comandos.ingreso(creado, CFG, *rutas, mala, "x")


def test_el_agente_no_puede_escribir_su_contabilidad(creado, rutas):
    """La contabilidad vive en el almacén del dueño, montado en solo lectura para el agente."""
    ids = cargar_ids(rutas[0])
    kw = next(c[1] for c in creado.llamadas if c[0] == "crear_despliegue")
    dueno = next(r for r in kw["resources"] if r["memory_store_id"] == ids["dueno"])
    assert dueno["access"] == "read_only"
    assert "/contabilidad.md" in creado.memoria[ids["dueno"]]
    assert "/contabilidad.md" not in creado.memoria[ids["vida"]]


def test_responder_y_leer(creado, rutas):
    comandos.responder(creado, rutas[0], "Adelante con la propuesta 1.")
    ids = cargar_ids(rutas[0])
    assert "Adelante con la propuesta 1." in creado.memoria[ids["dueno"]]["/respuestas.md"]
    assert "Diario" in comandos.leer(creado, rutas[0], "diario")
    assert "/trabajo/LEEME.md" in comandos.leer(creado, rutas[0], "trabajo")
    with pytest.raises(comandos.Error):
        comandos.leer(creado, rutas[0], "no-existe")


def test_comandos_sin_crear_avisan(rutas):
    with pytest.raises(comandos.Error, match="crear"):
        comandos.estado(PlataformaFalsa(), CFG, *rutas)


def test_ids_no_contienen_secretos(creado, rutas):
    texto = json.dumps(cargar_ids(rutas[0]))
    assert "sk-ant" not in texto
