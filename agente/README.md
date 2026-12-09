# Semilla: un agente que intenta ganarse la vida, pero con correa

Semilla es una versión más segura de la idea de *Conway Automaton*: un agente de IA que
trabaja solo por rondas, gasta de un "saldo de vida" y tiene que demostrar que sirve para
algo antes de que se le acabe. Si llega a cero, muere: se pausa y deja de gastar.

## En qué se diferencia de Automaton

| | Automaton | Semilla |
|---|---|---|
| Dónde trabaja | Puede ejecutar órdenes en tu propio ordenador | Siempre dentro de un contenedor de Anthropic, desechable |
| Dinero | Tiene una cartera cripto con la clave guardada en texto plano | **No toca dinero.** No tiene cartera, ni tarjetas, ni cuentas |
| Límite de gasto | Límites que en el código no hacen nada | Tope por ronda que aplica Anthropic, más el saldo de vida, más el límite de tu cuenta |
| Quién manda | Cualquiera que le escriba puede darle órdenes | Solo tú. Lo que lee en internet o en archivos es información, no órdenes |
| Acciones fuera | Publica, se registra y paga por su cuenta | **Nunca actúa fuera.** Te deja propuestas y tú decides |
| Auto-modificarse | Puede desactivar sus propias reglas | Sus reglas y su contabilidad son de solo lectura para él |
| Ingresos | Se los anota él | Solo cuentan los que **tú** apuntas |

## Cómo funciona, en sencillo

1. Cuatro veces al día (9:23, 13:23, 17:23 y 21:23, hora de España) se despierta una ronda.
2. Lee su memoria, su misión, su contabilidad y tus respuestas.
3. Trabaja en el contenedor con un tope de gasto por ronda (1 $ al principio).
4. Apunta lo que ha hecho y aprendido, y deja **propuestas** para lo que necesite de ti
   (publicar algo, abrir una cuenta, contactar a alguien...).
5. Tú lees las propuestas, contestas y, si algo da dinero de verdad, lo apuntas como ingreso.

Cuanto menos saldo le queda, menos puede gastar por ronda: normal, después ahorro (la mitad)
y después crítico (una cuarta parte). A cero muere. Si le das más vida o apuntas un ingreso,
revive (después usa `arrancar`).

## Lo que tienes que hacer tú (una sola vez)

1. **Pon la clave de la API.** En la configuración del entorno (menú del entorno →
   Editar → Variables de entorno) añade `AGENTE_CLAUDE_KEY` con tu clave de Claude.
   No la pegues nunca en el chat.
2. **Abre una sesión nueva** para que la vea.
3. Pide a Claude que ejecute `python -m agente crear`. Esto prepara todo y lo deja **dormido**.
4. Para una prueba: `python -m agente ronda`. Para que trabaje solo: `python -m agente arrancar`.

Después de `crear`, hay que guardar los cambios en el repositorio (carpeta `estado/`), porque
ahí se apunta qué agente es el tuyo y cuánto ha gastado. Claude lo hace por ti.

## Comandos

| Comando | Qué hace |
|---|---|
| `python -m agente crear` | Lo crea, o lo pone al día si cambias `config.json` o `mision.md` |
| `python -m agente arrancar` | Empiezan sus rondas programadas |
| `python -m agente pausar` | Se paran sus rondas. En pausa no gasta nada |
| `python -m agente ronda` | Lanza una ronda ahora mismo |
| `python -m agente estado` | Pone al día lo que ha gastado y te dice cómo va. **Úsalo a menudo** |
| `python -m agente leer propuestas` | Lees lo que te pide. También `alma`, `diario`, `aprendizajes`, `trabajo` o `todo` |
| `python -m agente responder "Sí a la 1, no a la 2"` | Le contestas. Lo leerá en su próxima ronda |
| `python -m agente ingreso 12,50 "venta de la guía"` | Apuntas dinero real que has cobrado gracias a él |
| `python -m agente vida 10` | Le das 10 $ más de vida |

## Ajustes (`config.json`)

- `vida_inicial_dolares`: lo máximo que puede gastar en total antes de morir (50 $).
- `presupuesto_ronda_dolares`: lo máximo por ronda cuando va bien (1 $).
- `horario_cron` y `zona_horaria`: cuándo se despierta.
- `modelo` y `esfuerzo`: qué cerebro usa y cuánto piensa.
- `web`: `false` por defecto. Con `true` puede buscar en internet. Es más útil, pero
  también más arriesgado, así que conviene activarlo cuando ya lo conozcas.

`mision.md` dice en qué intenta ganar dinero. Cámbiala y ejecuta `crear` para que la vea.

## Cosas que debes saber

- Funciona sobre los **agentes gestionados de Anthropic**, que todavía están en beta.
  Pueden cambiar.
- Cada ronda cuesta lo que piensa (tokens) más 0,08 $ por hora que el contenedor está
  encendido. Las dos cosas cuentan dentro del tope de cada ronda.
- Además de su saldo de vida, pon un **límite de gasto mensual en tu cuenta de la consola**
  de Anthropic. Es la última red de seguridad.
- `estado` es lo que apunta el gasto y lo mata si se queda sin saldo. Si no lo ejecutas,
  el tope por ronda sigue funcionando igual, pero la contabilidad se queda atrasada.
- Si en una ronda quiere hacer algo dudoso y se queda esperando permiso, `estado` se lo deniega.
- **Ganar dinero no está garantizado.** Lo normal es que al principio aprenda y proponga
  ideas, y que el dinero llegue (si llega) cuando tú publiques o vendas lo que prepare.

## Para quien programa

```
pip install -r requirements.txt pytest
python -m pytest -q
```

Las pruebas usan una plataforma falsa y un servidor falso: no necesitan clave ni gastan nada.
