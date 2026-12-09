"""Configuración del dueño (config.json). El agente no puede tocarla: vive fuera de su jaula."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent  # carpeta agente/
RUTA_CONFIG = RAIZ / "config.json"
RUTA_MISION = RAIZ / "mision.md"
DIR_ESTADO = RAIZ / "estado"
RUTA_IDS = DIR_ESTADO / "ids.json"
RUTA_CONTABILIDAD = DIR_ESTADO / "contabilidad.json"

ESFUERZOS = {"low", "medium", "high", "xhigh", "max"}


@dataclass(frozen=True)
class Config:
    nombre: str
    modelo: str
    esfuerzo: str
    vida_inicial_dolares: float
    presupuesto_ronda_dolares: float
    horario_cron: str
    zona_horaria: str
    web: bool

    @property
    def vida_inicial(self) -> int:
        return round(self.vida_inicial_dolares * 100)

    @property
    def presupuesto_ronda(self) -> int:
        return round(self.presupuesto_ronda_dolares * 100)


def cargar_config(ruta: Path = RUTA_CONFIG) -> Config:
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    cfg = Config(
        nombre=str(datos["nombre"]).strip(),
        modelo=str(datos["modelo"]).strip(),
        esfuerzo=str(datos.get("esfuerzo", "high")).strip(),
        vida_inicial_dolares=float(datos["vida_inicial_dolares"]),
        presupuesto_ronda_dolares=float(datos["presupuesto_ronda_dolares"]),
        horario_cron=str(datos["horario_cron"]).strip(),
        zona_horaria=str(datos.get("zona_horaria", "Europe/Madrid")).strip(),
        web=bool(datos.get("web", False)),
    )
    errores = []
    if not cfg.nombre:
        errores.append("'nombre' no puede estar vacío")
    if cfg.esfuerzo not in ESFUERZOS:
        errores.append(f"'esfuerzo' debe ser uno de {sorted(ESFUERZOS)}")
    if cfg.vida_inicial <= 0:
        errores.append("'vida_inicial_dolares' debe ser mayor que 0")
    if not 0 < cfg.presupuesto_ronda <= cfg.vida_inicial:
        errores.append("'presupuesto_ronda_dolares' debe ser mayor que 0 y no superar la vida inicial")
    if len(cfg.horario_cron.split()) != 5:
        errores.append("'horario_cron' debe tener 5 campos (minuto hora día mes día_semana)")
    if errores:
        raise ValueError("config.json no es válido: " + "; ".join(errores))
    return cfg


def cargar_mision(ruta: Path = RUTA_MISION) -> str:
    texto = ruta.read_text(encoding="utf-8").strip()
    if not texto:
        raise ValueError("mision.md está vacío: escribe qué debe intentar el agente.")
    return texto + "\n"


def cargar_ids(ruta: Path = RUTA_IDS) -> dict:
    if not ruta.exists():
        return {}
    return json.loads(ruta.read_text(encoding="utf-8"))


def guardar_ids(ids: dict, ruta: Path = RUTA_IDS) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(json.dumps(ids, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
