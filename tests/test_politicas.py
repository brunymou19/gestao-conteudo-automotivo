"""Padrao Strategy aplicado as politicas de agendamento (limite diario e intervalo minimo)."""
import pytest
from app import create_app
from app.agenda import service as agenda
from app.agenda.politicas import LimiteDiario, IntervaloMinimo
from app.conteudo import service as cs


@pytest.fixture
def conn(tmp_path):
    return create_app(str(tmp_path / "t.db"), secret_key="t").config["CONN"]


def novo(conn, t):
    return cs.criar_conteudo(conn, t)


def test_limite_diario_avisa_sem_bloquear(conn):
    ids = [novo(conn, f"c{i}") for i in range(3)]
    agenda.agendar(conn, ids[0], "2026-12-01", "10:00")
    agenda.agendar(conn, ids[1], "2026-12-01", "11:00")
    alerta = LimiteDiario(2, bloquear=False).verificar(conn, ids[2], "2026-12-01", "12:00")
    assert alerta is not None and "limite 2" in alerta


def test_limite_diario_bloqueia_quando_configurado(conn):
    ids = [novo(conn, f"c{i}") for i in range(3)]
    agenda.agendar(conn, ids[0], "2026-12-01", "10:00")
    agenda.agendar(conn, ids[1], "2026-12-01", "11:00")
    with pytest.raises(ValueError):
        LimiteDiario(2, bloquear=True).verificar(conn, ids[2], "2026-12-01", "12:00")


def test_intervalo_minimo_recusa_e_aceita(conn):
    a, b = novo(conn, "a"), novo(conn, "b")
    agenda.agendar(conn, a, "2026-12-01", "10:00")
    with pytest.raises(ValueError):
        IntervaloMinimo(30).verificar(conn, b, "2026-12-01", "10:29")
    assert IntervaloMinimo(30).verificar(conn, b, "2026-12-01", "10:30") is None


def test_trocar_as_politicas_nao_exige_mexer_em_agendar(conn, monkeypatch):
    monkeypatch.setattr(agenda, "politicas", lambda: [LimiteDiario(1, bloquear=True)], raising=False)
    a, b = novo(conn, "a"), novo(conn, "b")
    agenda.agendar(conn, a, "2026-12-01", "10:00")
    with pytest.raises(ValueError):
        agenda.agendar(conn, b, "2026-12-01", "15:00")