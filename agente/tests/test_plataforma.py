"""Comprueba lo que se enviaría a Anthropic, con un servidor falso (sin red y sin gastar)."""

import json

import anthropic
import httpx2 as httpx
import pytest

from agente.plataforma import FaltaClave, Plataforma


@pytest.fixture
def plataforma():
    enviados = []

    def servidor(req):
        enviados.append((req.method, req.url.path, dict(req.url.params), json.loads(req.content) if req.content else None))
        if req.url.path.endswith("/events"):
            return httpx.Response(200, json={"data": [{"type": "session.status_idle", "stop_reason": {"type": "requires_action", "event_ids": ["sevt_9"]}}], "next_page": None})
        if req.url.path == "/v1/sessions":
            return httpx.Response(200, json={"data": [{"id": "ses_1", "status": "idle", "created_at": "2026-12-08T08:00:00Z", "usage": {"list_cost": {"amount": "137", "currency": "USD"}}}], "next_page": None})
        return httpx.Response(200, json={"id": "obj_1", "version": 3, "data": [], "next_page": None})

    cliente = anthropic.Anthropic(api_key="prueba", http_client=httpx.Client(transport=httpx.MockTransport(servidor)))
    return Plataforma(cliente), enviados


def test_sin_clave_avisa(monkeypatch):
    monkeypatch.delenv("AGENTE_CLAUDE_KEY", raising=False)
    with pytest.raises(FaltaClave):
        Plataforma()


def test_jaula_sin_internet_por_defecto(plataforma):
    p, enviados = plataforma
    p.crear_entorno("semilla-jaula", web=False)
    _, ruta, _, cuerpo = enviados[-1]
    assert ruta == "/v1/environments"
    assert cuerpo["config"]["networking"]["type"] == "limited"


def test_agente_con_modelo_esfuerzo_y_sin_web(plataforma):
    p, enviados = plataforma
    assert p.crear_agente("Semilla", "claude-opus-5-5", "high", "reglas", web=False) == ("obj_1", 3)
    cuerpo = enviados[-1][3]
    assert cuerpo["model"] == {"id": "claude-opus-5-5", "effort": "high"}
    caja = cuerpo["tools"][0]
    assert caja["default_config"]["permission_policy"] == {"type": "auto"}
    assert {c["name"]: c["enabled"] for c in caja["configs"]} == {"web_fetch": False, "web_search": False}


def test_coste_de_las_rondas(plataforma):
    p, _ = plataforma
    [s] = p.sesiones("depl_1")
    assert (s.id, s.coste) == ("ses_1", 137)


def test_deniega_lo_pendiente(plataforma):
    p, enviados = plataforma
    assert p.aprobaciones_pendientes("ses_1") == ["sevt_9"]
    p.denegar("ses_1", ["sevt_9"], "no")
    _, ruta, _, cuerpo = enviados[-1]
    assert ruta == "/v1/sessions/ses_1/events"
    assert cuerpo["events"][0] == {"type": "user.tool_confirmation", "tool_use_id": "sevt_9", "result": "deny", "deny_message": "no"}
