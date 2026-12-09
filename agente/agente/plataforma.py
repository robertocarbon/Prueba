"""Todo lo que habla con Anthropic está aquí (agentes gestionados, en beta).

Anthropic ejecuta el agente dentro de un contenedor suyo (la "jaula"), aplica el tope de
gasto de cada ronda y guarda la memoria. Este módulo solo crea y gobierna esas piezas.
La clave de la API nunca entra en la jaula: se queda en este lado.
"""

from __future__ import annotations

import os
from dataclasses import dataclass

VARIABLE_CLAVE = "AGENTE_CLAUDE_KEY"


class FaltaClave(RuntimeError):
    pass


@dataclass
class Sesion:
    id: str
    estado: str
    creada: str
    coste: int  # céntimos, a precio de lista


def presupuesto(centimos: int) -> dict:
    return {"type": "limit", "max_list_cost": {"amount": str(int(centimos)), "currency": "USD"}}


def herramientas(web: bool) -> list[dict]:
    """Herramientas del agente dentro de su jaula.

    'auto': Anthropic revisa cada llamada y bloquea las peligrosas. Las dudosas se quedan
    esperando y el panel de control las deniega, porque en las rondas nadie está mirando.
    """
    return [
        {
            "type": "agent_toolset_20260401",
            "default_config": {"enabled": True, "permission_policy": {"type": "auto"}},
            "configs": [
                {"name": "web_fetch", "enabled": web},
                {"name": "web_search", "enabled": web},
            ],
        }
    ]


def red(web: bool) -> dict:
    if web:
        return {"type": "unrestricted"}
    return {"type": "limited", "allow_package_managers": True, "allow_mcp_servers": False}


class Plataforma:
    def __init__(self, cliente=None):
        if cliente is None:
            clave = os.environ.get(VARIABLE_CLAVE, "").strip()
            if not clave:
                raise FaltaClave(
                    f"No encuentro la clave de la API. Añádela como variable de entorno '{VARIABLE_CLAVE}' "
                    "en la configuración del entorno y abre una sesión nueva."
                )
            import anthropic

            cliente = anthropic.Anthropic(api_key=clave)
        self.c = cliente

    # ── entorno (la jaula) ──────────────────────────────────────────────
    def crear_entorno(self, nombre: str, web: bool) -> str:
        return self.c.beta.environments.create(name=nombre, config={"type": "cloud", "networking": red(web)}).id

    def actualizar_entorno(self, entorno_id: str, web: bool) -> None:
        self.c.beta.environments.update(entorno_id, config={"type": "cloud", "networking": red(web)})

    # ── memoria ─────────────────────────────────────────────────────────
    def crear_almacen(self, nombre: str, descripcion: str) -> str:
        return self.c.beta.memory_stores.create(name=nombre, description=descripcion).id

    def _buscar(self, almacen_id: str, ruta: str):
        carpeta = ruta.rsplit("/", 1)[0] + "/"
        for m in self.c.beta.memory_stores.memories.list(almacen_id, path_prefix=carpeta):
            if getattr(m, "type", None) == "memory" and m.path == ruta:
                return m
        return None

    def escribir_memoria(self, almacen_id: str, ruta: str, contenido: str) -> None:
        existente = self._buscar(almacen_id, ruta)
        if existente is None:
            self.c.beta.memory_stores.memories.create(almacen_id, path=ruta, content=contenido)
        else:
            self.c.beta.memory_stores.memories.update(existente.id, memory_store_id=almacen_id, content=contenido)

    def leer_memoria(self, almacen_id: str, ruta: str) -> str | None:
        existente = self._buscar(almacen_id, ruta)
        if existente is None:
            return None
        return self.c.beta.memory_stores.memories.retrieve(existente.id, memory_store_id=almacen_id).content

    def listar_memoria(self, almacen_id: str) -> list[str]:
        return sorted(
            m.path for m in self.c.beta.memory_stores.memories.list(almacen_id, path_prefix="/")
            if getattr(m, "type", None) == "memory"
        )

    # ── agente ──────────────────────────────────────────────────────────
    def crear_agente(self, nombre: str, modelo: str, esfuerzo: str, sistema: str, web: bool) -> tuple[str, int]:
        a = self.c.beta.agents.create(
            name=nombre,
            model={"id": modelo, "effort": esfuerzo},
            system=sistema,
            tools=herramientas(web),
        )
        return a.id, a.version

    def actualizar_agente(self, agente_id: str, nombre: str, modelo: str, esfuerzo: str, sistema: str, web: bool) -> int:
        a = self.c.beta.agents.update(
            agente_id,
            name=nombre,
            model={"id": modelo, "effort": esfuerzo},
            system=sistema,
            tools=herramientas(web),
        )
        return a.version

    # ── despliegue (las rondas programadas) ─────────────────────────────
    def crear_despliegue(self, **kw) -> str:
        return self.c.beta.deployments.create(**kw).id

    def actualizar_despliegue(self, despliegue_id: str, **kw) -> None:
        self.c.beta.deployments.update(despliegue_id, **kw)

    def pausar(self, despliegue_id: str) -> None:
        self.c.beta.deployments.pause(despliegue_id)

    def reanudar(self, despliegue_id: str) -> None:
        self.c.beta.deployments.unpause(despliegue_id)

    def ronda_ahora(self, despliegue_id: str) -> None:
        self.c.beta.deployments.run(despliegue_id)

    def estado_despliegue(self, despliegue_id: str) -> tuple[str, list[str]]:
        d = self.c.beta.deployments.retrieve(despliegue_id)
        proximas = list(getattr(d.schedule, "upcoming_runs_at", None) or [])
        return d.status, [str(p) for p in proximas]

    # ── sesiones (cada ronda es una sesión) ─────────────────────────────
    def sesiones(self, despliegue_id: str) -> list[Sesion]:
        resultado = []
        for s in self.c.beta.sessions.list(deployment_id=despliegue_id, limit=100):
            coste = 0
            usage = getattr(s, "usage", None)
            list_cost = getattr(usage, "list_cost", None) if usage else None
            if list_cost is not None and getattr(list_cost, "amount", None) is not None:
                coste = int(list_cost.amount)
            resultado.append(Sesion(id=s.id, estado=s.status, creada=str(s.created_at), coste=coste))
        return resultado

    def aprobaciones_pendientes(self, sesion_id: str) -> list[str]:
        """IDs de las acciones que esperan un sí o un no de una persona."""
        eventos = self.c.beta.sessions.events.list(
            sesion_id, types=["session.status_idle"], order="desc", limit=1
        )
        for ev in eventos.data:
            motivo = getattr(ev, "stop_reason", None)
            if getattr(motivo, "type", None) == "requires_action":
                return list(getattr(motivo, "event_ids", None) or [])
        return []

    def denegar(self, sesion_id: str, eventos: list[str], mensaje: str) -> None:
        self.c.beta.sessions.events.send(
            sesion_id,
            events=[
                {"type": "user.tool_confirmation", "tool_use_id": e, "result": "deny", "deny_message": mensaje}
                for e in eventos
            ],
        )
