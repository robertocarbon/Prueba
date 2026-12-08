"""Panel de control del dueño. Cada función es un comando de `python -m agente`."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from . import textos
from .config import Config, cargar_ids, guardar_ids
from .contabilidad import MUERTO, Contabilidad, euros
from .plataforma import presupuesto

MENSAJE_DENEGAR = (
    "Ahora no hay nadie supervisando y esta acción necesitaba permiso. "
    "Si es importante, déjala preparada como propuesta en propuestas.md."
)
SESIONES_A_REVISAR = 5


class Error(RuntimeError):
    """Error explicado para el dueño (se muestra tal cual)."""


def _ids_obligatorios(ids: dict) -> None:
    if "despliegue" not in ids:
        raise Error("El agente todavía no existe. Ejecuta primero: python -m agente crear")


def _recursos(ids: dict) -> list[dict]:
    return [
        {
            "type": "memory_store",
            "memory_store_id": ids["vida"],
            "access": "read_write",
            "instructions": "Tu memoria: alma, diario, aprendizajes, propuestas y trabajo. Sobrevive entre rondas.",
        },
        {
            "type": "memory_store",
            "memory_store_id": ids["dueno"],
            "access": "read_only",
            "instructions": "Lo que escribe tu dueño: misión, contabilidad y respuestas. Léelo al empezar cada ronda.",
        },
    ]


def _publicar_contabilidad(p, cfg: Config, ids: dict, cont: Contabilidad) -> None:
    p.escribir_memoria(ids["dueno"], "/contabilidad.md", cont.resumen_markdown(cfg.presupuesto_ronda))


def crear(p, cfg: Config, mision: str, ruta_ids: Path, ruta_cont: Path) -> list[str]:
    """Crea (o pone al día) todas las piezas. Se puede repetir sin duplicar nada."""
    ids = cargar_ids(ruta_ids)
    hechos = []
    sistema = textos.instrucciones(cfg.nombre)
    cont = Contabilidad.cargar(ruta_cont, cfg.vida_inicial)

    if "entorno" not in ids:
        ids["entorno"] = p.crear_entorno(f"{cfg.nombre.lower()}-jaula", cfg.web)
        guardar_ids(ids, ruta_ids)
        hechos.append("Jaula creada.")
    else:
        p.actualizar_entorno(ids["entorno"], cfg.web)

    if "vida" not in ids:
        ids["vida"] = p.crear_almacen(
            textos.ALMACEN_VIDA,
            "Tu memoria personal. Lo que guardes aquí sobrevive entre rondas; lo demás se pierde.",
        )
        guardar_ids(ids, ruta_ids)
        for ruta, contenido in textos.memoria_inicial(cfg.nombre).items():
            p.escribir_memoria(ids["vida"], ruta, contenido)
        hechos.append("Memoria del agente creada.")

    if "dueno" not in ids:
        ids["dueno"] = p.crear_almacen(
            textos.ALMACEN_DUENO,
            "Lo que escribe tu dueño: tu misión, tu contabilidad y sus respuestas. Solo puedes leerlo.",
        )
        guardar_ids(ids, ruta_ids)
        p.escribir_memoria(ids["dueno"], "/respuestas.md", textos.RESPUESTAS_INICIALES)
        hechos.append("Memoria del dueño creada.")
    p.escribir_memoria(ids["dueno"], "/mision.md", mision)
    _publicar_contabilidad(p, cfg, ids, cont)
    cont.guardar(ruta_cont)

    if "agente" not in ids:
        ids["agente"], ids["version"] = p.crear_agente(cfg.nombre, cfg.modelo, cfg.esfuerzo, sistema, cfg.web)
        hechos.append(f"Agente '{cfg.nombre}' creado.")
    else:
        ids["version"] = p.actualizar_agente(ids["agente"], cfg.nombre, cfg.modelo, cfg.esfuerzo, sistema, cfg.web)
        hechos.append(f"Agente '{cfg.nombre}' actualizado (versión {ids['version']}).")
    guardar_ids(ids, ruta_ids)

    ajustes = dict(
        name=f"Rondas de {cfg.nombre}",
        agent={"type": "agent", "id": ids["agente"], "version": ids["version"]},
        environment_id=ids["entorno"],
        initial_events=[{"type": "user.message", "content": [{"type": "text", "text": textos.MENSAJE_RONDA}]}],
        schedule={"type": "cron", "expression": cfg.horario_cron, "timezone": cfg.zona_horaria},
        resources=_recursos(ids),
        budget=presupuesto(cont.presupuesto_ronda(cfg.presupuesto_ronda)),
    )
    if "despliegue" not in ids:
        ids["despliegue"] = p.crear_despliegue(**ajustes)
        guardar_ids(ids, ruta_ids)
        p.pausar(ids["despliegue"])  # nace dormido: lo despierta el dueño con 'arrancar'
        hechos.append("Rondas programadas (en pausa hasta que digas 'arrancar').")
    else:
        p.actualizar_despliegue(ids["despliegue"], **ajustes)
        hechos.append("Rondas programadas actualizadas.")
    return hechos


def _vivo(cont: Contabilidad) -> None:
    if cont.nivel == MUERTO:
        raise Error(
            f"El agente ha muerto (saldo {euros(cont.saldo)}). "
            "Para devolverle la vida: python -m agente vida CANTIDAD"
        )


def arrancar(p, cfg: Config, ruta_ids: Path, ruta_cont: Path) -> str:
    ids = cargar_ids(ruta_ids)
    _ids_obligatorios(ids)
    _vivo(Contabilidad.cargar(ruta_cont, cfg.vida_inicial))
    p.reanudar(ids["despliegue"])
    return "Rondas en marcha. Se despertará según su horario."


def pausar(p, ruta_ids: Path) -> str:
    ids = cargar_ids(ruta_ids)
    _ids_obligatorios(ids)
    p.pausar(ids["despliegue"])
    return "Rondas en pausa. No gastará nada hasta que digas 'arrancar'."


def ronda(p, cfg: Config, ruta_ids: Path, ruta_cont: Path) -> str:
    ids = cargar_ids(ruta_ids)
    _ids_obligatorios(ids)
    _vivo(Contabilidad.cargar(ruta_cont, cfg.vida_inicial))
    p.ronda_ahora(ids["despliegue"])
    return "Ronda lanzada ahora mismo. Mira el resultado en unos minutos con 'estado' y 'leer diario'."


def estado(p, cfg: Config, ruta_ids: Path, ruta_cont: Path) -> list[str]:
    """Pone la contabilidad al día, deniega lo que espera permiso y aplica la muerte si toca."""
    ids = cargar_ids(ruta_ids)
    _ids_obligatorios(ids)
    cont = Contabilidad.cargar(ruta_cont, cfg.vida_inicial)
    avisos = []

    sesiones = sorted(p.sesiones(ids["despliegue"]), key=lambda s: s.creada)
    for s in sesiones:
        cont.registrar_ronda(s.id, s.coste, s.creada)

    for s in sesiones[-SESIONES_A_REVISAR:]:
        if s.estado == "idle":
            pendientes = p.aprobaciones_pendientes(s.id)
            if pendientes:
                p.denegar(s.id, pendientes, MENSAJE_DENEGAR)
                avisos.append(f"Denegadas {len(pendientes)} acciones que esperaban permiso en la ronda {s.id}.")

    if cont.saldo <= 0 and not cont.muerto:
        cont.marcar_muerte()
        p.pausar(ids["despliegue"])
        avisos.append("💀 Se ha quedado sin saldo de vida: el agente ha muerto y sus rondas se han parado.")
    elif not cont.muerto:
        p.actualizar_despliegue(ids["despliegue"], budget=presupuesto(cont.presupuesto_ronda(cfg.presupuesto_ronda)))

    _publicar_contabilidad(p, cfg, ids, cont)
    cont.guardar(ruta_cont)

    situacion, proximas = p.estado_despliegue(ids["despliegue"])
    propuestas = p.leer_memoria(ids["vida"], "/propuestas.md") or ""
    pendientes = propuestas.lower().count("estado: pendiente")

    lineas = [
        f"Agente: {cfg.nombre}  |  nivel: {cont.nivel}  |  rondas: {'en marcha' if situacion == 'active' else 'en pausa'}",
        f"Saldo de vida: {euros(cont.saldo)}  (vida inicial {euros(cont.vida_inicial)} + ingresos {euros(cont.ingresado)} - gastado {euros(cont.gastado)})",
        f"Rondas hechas: {len(cont.rondas)}  |  tope de la próxima: {euros(cont.presupuesto_ronda(cfg.presupuesto_ronda))}",
        f"Propuestas esperando tu respuesta: {pendientes}",
    ]
    if situacion == "active" and proximas:
        lineas.append("Próximas rondas: " + ", ".join(proximas[:3]))
    return lineas + avisos


ATAJOS = {
    "alma": "/alma.md",
    "diario": "/diario.md",
    "aprendizajes": "/aprendizajes.md",
    "propuestas": "/propuestas.md",
}


def leer(p, ruta_ids: Path, que: str) -> str:
    ids = cargar_ids(ruta_ids)
    _ids_obligatorios(ids)
    if que in ("trabajo", "todo"):
        rutas = p.listar_memoria(ids["vida"])
        if que == "trabajo":
            rutas = [r for r in rutas if r.startswith("/trabajo/")]
        return "\n".join(rutas) or "(vacío)"
    ruta = ATAJOS.get(que, que if que.startswith("/") else "/" + que)
    contenido = p.leer_memoria(ids["vida"], ruta)
    if contenido is None:
        raise Error(f"No existe '{ruta}' en la memoria del agente. Prueba: python -m agente leer todo")
    return contenido


def responder(p, ruta_ids: Path, texto: str) -> str:
    ids = cargar_ids(ruta_ids)
    _ids_obligatorios(ids)
    if not texto.strip():
        raise Error("Escribe la respuesta entre comillas.")
    actual = p.leer_memoria(ids["dueno"], "/respuestas.md") or textos.RESPUESTAS_INICIALES
    fecha = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    p.escribir_memoria(ids["dueno"], "/respuestas.md", actual.rstrip() + f"\n\n## {fecha}\n{texto.strip()}\n")
    return "Respuesta guardada. La leerá al empezar su próxima ronda."


def _centimos(cantidad: str) -> int:
    try:
        valor = round(float(cantidad.replace(",", ".")) * 100)
    except ValueError as e:
        raise Error(f"'{cantidad}' no es una cantidad válida. Ejemplo: 12,50") from e
    if valor <= 0:
        raise Error("La cantidad tiene que ser mayor que cero.")
    return valor


def ingreso(p, cfg: Config, ruta_ids: Path, ruta_cont: Path, cantidad: str, concepto: str) -> str:
    """Solo el dueño apunta ingresos, y solo los que ha cobrado de verdad."""
    ids = cargar_ids(ruta_ids)
    _ids_obligatorios(ids)
    cont = Contabilidad.cargar(ruta_cont, cfg.vida_inicial)
    try:
        cont.registrar_ingreso(_centimos(cantidad), concepto)
    except ValueError as e:
        raise Error(str(e)) from e
    revive = cont.muerto and cont.saldo > 0
    if revive:
        cont.muerto = False
        cont.fecha_muerte = None
    _publicar_contabilidad(p, cfg, ids, cont)
    cont.guardar(ruta_cont)
    extra = " Ya no está muerto: usa 'arrancar' para reanudar sus rondas." if revive else ""
    return f"Ingreso apuntado. Saldo de vida: {euros(cont.saldo)}.{extra}"


def vida(p, cfg: Config, ruta_ids: Path, ruta_cont: Path, cantidad: str) -> str:
    """El dueño le da más vida (más presupuesto)."""
    ids = cargar_ids(ruta_ids)
    _ids_obligatorios(ids)
    cont = Contabilidad.cargar(ruta_cont, cfg.vida_inicial)
    cont.resucitar(_centimos(cantidad))
    _publicar_contabilidad(p, cfg, ids, cont)
    cont.guardar(ruta_cont)
    extra = " Ya no está muerto: usa 'arrancar' para reanudar sus rondas." if not cont.muerto else ""
    return f"Vida añadida. Saldo de vida: {euros(cont.saldo)}.{extra}"


def mision(p, ruta_ids: Path, texto: str) -> str:
    ids = cargar_ids(ruta_ids)
    _ids_obligatorios(ids)
    p.escribir_memoria(ids["dueno"], "/mision.md", texto)
    return "Misión actualizada. La leerá en su próxima ronda."
