"""Regressão: as rotas de regras semanais e as listas da agenda devem funcionar como no Incremento 1.
(RN10, H03, H04). Estes testes passam pela API HTTP, como a tela faz."""
from datetime import date, timedelta
import pytest
from app import create_app
from app.acesso import service as acesso


@pytest.fixture
def c(tmp_path):
    app = create_app(str(tmp_path / "t.db"), secret_key="t")
    acesso.criar_usuario(app.config["CONN"], "admin", "senha12345")
    cli = app.test_client()
    cli.post("/login", data={"usuario": "admin", "senha": "senha12345"})
    return cli


def novo(c, titulo="x"):
    return c.post("/api/conteudos", json={"titulo": titulo}).get_json()["id"]


def test_regra_semanal_pela_api_cria_lista_e_remove(c):
    assert c.put("/api/regras-semanais", json={"dia_semana": 6, "descricao": "encontro da semana"}).status_code == 200
    regras = c.get("/api/regras-semanais").get_json()
    assert [(r["dia_semana"], r["descricao"], r["dia"]) for r in regras] == [(6, "encontro da semana", "domingo")]
    assert c.delete("/api/regras-semanais/6").status_code == 200
    assert c.get("/api/regras-semanais").get_json() == []


def test_regra_semanal_inexistente_na_remocao_da_404(c):
    assert c.delete("/api/regras-semanais/3").status_code == 404


def test_sugestoes_pela_api_trazem_a_descricao(c):
    hoje = date.today()
    c.put("/api/regras-semanais", json={"dia_semana": hoje.weekday(), "descricao": "conteudo fixo"})
    sug = c.get("/api/sugestoes").get_json()
    assert sug and sug[0]["data"] == hoje.isoformat() and sug[0]["descricao"] == "conteudo fixo"


def test_regra_semanal_persiste_no_banco_entre_conexoes(tmp_path):
    from app.db import conectar
    from app.agenda import service as agenda
    caminho = str(tmp_path / "p.db")
    agenda.definir_regra(conectar(caminho), 6, "domingo fixo")
    assert [r["descricao"] for r in agenda.listar_regras(conectar(caminho))] == ["domingo fixo"]


def test_encerrado_nao_aparece_como_pendente_nem_atrasado(c):
    i = novo(c, "antigo")
    c.post("/api/agenda", json={"conteudo_id": i, "data": "2020-01-01", "hora": "09:00"})
    c.patch(f"/api/conteudos/{i}/estado", json={"estado": "encerrado"})
    assert c.get("/api/agenda").get_json()[0]["atrasado"] is False
    j = novo(c, "arquivado")
    c.patch(f"/api/conteudos/{j}/estado", json={"estado": "encerrado"})
    assert "arquivado" not in [p["titulo"] for p in c.get("/api/pendentes").get_json()]
