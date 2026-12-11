"""M15 - intervalo minimo configuravel entre publicacoes do mesmo dia.
Casos derivados dos criterios de aceitacao ja registrados no pedido de mudanca (N = 30)."""
import pytest
from app import create_app
from app.acesso import service as acesso
from app.agenda import service as agenda
from app.conteudo import service as cs


@pytest.fixture
def conn(tmp_path):
    app = create_app(str(tmp_path / "t.db"), secret_key="t")
    return app.config["CONN"]


def novo(conn, titulo):
    return cs.criar_conteudo(conn, titulo)


def test_diferenca_menor_que_n_e_recusada(conn, monkeypatch):
    monkeypatch.setattr(agenda, "INTERVALO_MINIMO_MINUTOS", 30, raising=False)
    a, b = novo(conn, "a"), novo(conn, "b")
    agenda.agendar(conn, a, "2026-12-01", "10:00")
    with pytest.raises(ValueError, match="30"):
        agenda.agendar(conn, b, "2026-12-01", "10:29")


def test_diferenca_igual_a_n_e_aceita(conn, monkeypatch):
    monkeypatch.setattr(agenda, "INTERVALO_MINIMO_MINUTOS", 30, raising=False)
    a, b = novo(conn, "a"), novo(conn, "b")
    agenda.agendar(conn, a, "2026-12-01", "10:00")
    agenda.agendar(conn, b, "2026-12-01", "10:30")


def test_diferenca_maior_que_n_e_aceita(conn, monkeypatch):
    monkeypatch.setattr(agenda, "INTERVALO_MINIMO_MINUTOS", 30, raising=False)
    a, b = novo(conn, "a"), novo(conn, "b")
    agenda.agendar(conn, a, "2026-12-01", "10:00")
    agenda.agendar(conn, b, "2026-12-01", "10:31")


def test_dia_diferente_e_ignorado(conn, monkeypatch):
    monkeypatch.setattr(agenda, "INTERVALO_MINIMO_MINUTOS", 30, raising=False)
    a, b = novo(conn, "a"), novo(conn, "b")
    agenda.agendar(conn, a, "2026-12-01", "23:50")
    agenda.agendar(conn, b, "2026-12-02", "00:05")


def test_n_zero_mantem_comportamento_atual(conn):
    a, b = novo(conn, "a"), novo(conn, "b")
    agenda.agendar(conn, a, "2026-12-01", "10:00")
    agenda.agendar(conn, b, "2026-12-01", "10:01")


def test_reagendar_o_mesmo_conteudo_nao_conflita_com_ele_mesmo(conn, monkeypatch):
    monkeypatch.setattr(agenda, "INTERVALO_MINIMO_MINUTOS", 30, raising=False)
    a = novo(conn, "a")
    agenda.agendar(conn, a, "2026-12-01", "10:00")
    agenda.agendar(conn, a, "2026-12-01", "10:10")


def test_mover_tambem_respeita_o_intervalo(conn, monkeypatch):
    monkeypatch.setattr(agenda, "INTERVALO_MINIMO_MINUTOS", 30, raising=False)
    a, b = novo(conn, "a"), novo(conn, "b")
    agenda.agendar(conn, a, "2026-12-01", "10:00")
    agenda.agendar(conn, b, "2026-12-02", "10:10")
    with pytest.raises(ValueError):
        agenda.mover(conn, b, "2026-12-01")


# --- N configurável sem editar código: variável de ambiente INTERVALO_MINIMO_MINUTOS ---
def test_ler_intervalo_sem_variavel_e_zero():
    assert agenda.ler_intervalo({}) == 0


def test_ler_intervalo_le_inteiro_da_variavel():
    assert agenda.ler_intervalo({"INTERVALO_MINIMO_MINUTOS": "30"}) == 30


@pytest.mark.parametrize("valor", ["abc", "-5", "2.5"])
def test_ler_intervalo_invalido_e_recusado(valor):
    with pytest.raises(ValueError, match="INTERVALO_MINIMO_MINUTOS"):
        agenda.ler_intervalo({"INTERVALO_MINIMO_MINUTOS": valor})