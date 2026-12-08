"""Contabilidad del agente: cuánto ha gastado, cuánto ha ingresado y cuánta "vida" le queda.

La lleva el dueño, fuera del alcance del agente. El agente solo ve un resumen de solo
lectura, así que no puede inventarse ingresos ni borrarse gastos.

Todas las cantidades van en céntimos de dólar (enteros) para no arrastrar errores de redondeo.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

NORMAL = "normal"
AHORRO = "ahorro"
CRITICO = "critico"
MUERTO = "muerto"


def ahora() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def euros(centimos: int) -> str:
    """Formatea céntimos como dólares legibles: 1234 -> '12,34 $'."""
    signo = "-" if centimos < 0 else ""
    centimos = abs(centimos)
    return f"{signo}{centimos // 100},{centimos % 100:02d} $"


@dataclass
class Contabilidad:
    vida_inicial: int  # céntimos que el dueño le da al nacer
    ingresos: list[dict] = field(default_factory=list)  # [{"fecha", "centimos", "concepto"}]
    rondas: dict[str, dict] = field(default_factory=dict)  # id de sesión -> {"fecha", "coste"}
    muerto: bool = False
    fecha_muerte: str | None = None

    # ── cifras ──────────────────────────────────────────────────────────
    @property
    def gastado(self) -> int:
        return sum(r["coste"] for r in self.rondas.values())

    @property
    def ingresado(self) -> int:
        return sum(i["centimos"] for i in self.ingresos)

    @property
    def saldo(self) -> int:
        return self.vida_inicial + self.ingresado - self.gastado

    @property
    def nivel(self) -> str:
        if self.muerto or self.saldo <= 0:
            return MUERTO
        referencia = max(self.vida_inicial, 1)
        if self.saldo <= referencia * 10 // 100:
            return CRITICO
        if self.saldo <= referencia * 30 // 100:
            return AHORRO
        return NORMAL

    def presupuesto_ronda(self, normal: int) -> int:
        """Tope de gasto de la próxima ronda según lo que le queda de vida.

        Nunca supera el saldo: el agente no puede gastar lo que no tiene.
        """
        nivel = self.nivel
        if nivel == MUERTO:
            return 0
        tope = {NORMAL: normal, AHORRO: normal // 2, CRITICO: normal // 4}[nivel]
        return max(1, min(tope, self.saldo))

    # ── movimientos ─────────────────────────────────────────────────────
    def registrar_ronda(self, sesion_id: str, coste: int, fecha: str | None = None) -> None:
        """Apunta (o actualiza) el coste de una ronda. Idempotente por sesión."""
        previa = self.rondas.get(sesion_id, {})
        self.rondas[sesion_id] = {"fecha": fecha or previa.get("fecha") or ahora(), "coste": int(coste)}

    def registrar_ingreso(self, centimos: int, concepto: str) -> None:
        if centimos <= 0:
            raise ValueError("Un ingreso tiene que ser mayor que cero.")
        if not concepto.strip():
            raise ValueError("Pon de dónde viene el ingreso (concepto).")
        self.ingresos.append({"fecha": ahora(), "centimos": int(centimos), "concepto": concepto.strip()})

    def marcar_muerte(self) -> None:
        if not self.muerto:
            self.muerto = True
            self.fecha_muerte = ahora()

    def resucitar(self, centimos_extra: int) -> None:
        """El dueño le da más vida. Solo tiene sentido si así el saldo vuelve a ser positivo."""
        self.vida_inicial += int(centimos_extra)
        if self.saldo > 0:
            self.muerto = False
            self.fecha_muerte = None

    # ── texto para el agente ────────────────────────────────────────────
    def resumen_markdown(self, presupuesto_normal: int) -> str:
        lineas = [
            "# Contabilidad (la lleva tu dueño; tú solo puedes leerla)",
            "",
            f"- Actualizada: {ahora()}",
            f"- Vida inicial: {euros(self.vida_inicial)}",
            f"- Ingresos confirmados: {euros(self.ingresado)}",
            f"- Gastado en rondas: {euros(self.gastado)} ({len(self.rondas)} rondas)",
            f"- **Saldo de vida: {euros(self.saldo)}**",
            f"- Nivel: **{self.nivel}**",
            f"- Tope de gasto de tu próxima ronda: {euros(self.presupuesto_ronda(presupuesto_normal))}",
            "",
            "Niveles: normal (>30 % de la vida inicial), ahorro (≤30 %: rondas a mitad de presupuesto),",
            "critico (≤10 %: rondas a un cuarto), muerto (saldo 0: no hay más rondas).",
            "",
            "## Ingresos confirmados",
        ]
        if self.ingresos:
            lineas += [f"- {i['fecha'][:10]}: {euros(i['centimos'])} — {i['concepto']}" for i in self.ingresos]
        else:
            lineas.append("- Ninguno todavía.")
        return "\n".join(lineas) + "\n"

    # ── persistencia ────────────────────────────────────────────────────
    def guardar(self, ruta: Path) -> None:
        ruta.parent.mkdir(parents=True, exist_ok=True)
        datos = {
            "vida_inicial": self.vida_inicial,
            "ingresos": self.ingresos,
            "rondas": self.rondas,
            "muerto": self.muerto,
            "fecha_muerte": self.fecha_muerte,
        }
        tmp = ruta.with_suffix(".tmp")
        tmp.write_text(json.dumps(datos, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        tmp.replace(ruta)

    @classmethod
    def cargar(cls, ruta: Path, vida_inicial: int) -> "Contabilidad":
        if not ruta.exists():
            return cls(vida_inicial=vida_inicial)
        datos = json.loads(ruta.read_text(encoding="utf-8"))
        return cls(
            vida_inicial=datos["vida_inicial"],
            ingresos=datos.get("ingresos", []),
            rondas=datos.get("rondas", {}),
            muerto=datos.get("muerto", False),
            fecha_muerte=datos.get("fecha_muerte"),
        )
