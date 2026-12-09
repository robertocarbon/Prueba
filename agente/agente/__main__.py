"""Panel de control: python -m agente <comando>

Ejecuta 'python -m agente --help' para ver los comandos.
"""

from __future__ import annotations

import argparse
import sys

from . import comandos
from .config import RUTA_CONTABILIDAD, RUTA_IDS, cargar_config, cargar_mision
from .plataforma import FaltaClave, Plataforma

AYUDA = """
Comandos:
  crear                 Crea el agente (o lo pone al día si cambias config.json o mision.md).
  arrancar              Pone en marcha sus rondas programadas.
  pausar                Para sus rondas (no gasta nada mientras esté en pausa).
  ronda                 Lanza una ronda ahora mismo.
  estado                Pone al día la contabilidad y te enseña cómo va.
  leer QUE              Lee su memoria: alma, diario, aprendizajes, propuestas, trabajo, todo o una ruta.
  responder "TEXTO"     Contesta a sus propuestas (lo leerá en su próxima ronda).
  ingreso CANTIDAD "DE DÓNDE"   Apunta un ingreso real que hayas cobrado gracias a él.
  vida CANTIDAD         Le das más saldo de vida (en dólares).
"""


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m agente", description="Panel de control del agente.",
                                     epilog=AYUDA, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="comando", required=True)
    for nombre in ("crear", "arrancar", "pausar", "ronda", "estado"):
        sub.add_parser(nombre)
    sub.add_parser("leer").add_argument("que")
    sub.add_parser("responder").add_argument("texto")
    p_ing = sub.add_parser("ingreso")
    p_ing.add_argument("cantidad")
    p_ing.add_argument("concepto")
    sub.add_parser("vida").add_argument("cantidad")
    args = parser.parse_args(argv)

    try:
        cfg = cargar_config()
        p = Plataforma()
        ids, cont = RUTA_IDS, RUTA_CONTABILIDAD
        match args.comando:
            case "crear":
                salida = comandos.crear(p, cfg, cargar_mision(), ids, cont)
            case "arrancar":
                salida = comandos.arrancar(p, cfg, ids, cont)
            case "pausar":
                salida = comandos.pausar(p, ids)
            case "ronda":
                salida = comandos.ronda(p, cfg, ids, cont)
            case "estado":
                salida = comandos.estado(p, cfg, ids, cont)
            case "leer":
                salida = comandos.leer(p, ids, args.que)
            case "responder":
                salida = comandos.responder(p, ids, args.texto)
            case "ingreso":
                salida = comandos.ingreso(p, cfg, ids, cont, args.cantidad, args.concepto)
            case "vida":
                salida = comandos.vida(p, cfg, ids, cont, args.cantidad)
    except (comandos.Error, FaltaClave, ValueError) as e:
        print(f"⚠️  {e}", file=sys.stderr)
        return 1

    print("\n".join(salida) if isinstance(salida, list) else salida)
    return 0


if __name__ == "__main__":
    sys.exit(main())
