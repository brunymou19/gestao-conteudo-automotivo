"""Carrega DADOS FICTÍCIOS para demonstração e avaliação (nenhum dado real de pessoa ou cliente).
Uso (depois de python criar_admin.py):  python popular_demo.py
Só funciona em banco sem conteúdos, para não misturar com dados reais."""
from datetime import date, timedelta
from app.db import conectar
from app.conteudo import service as cs
from app.agenda import service as agenda
from app.eventos_oportunidades import service as eo
from app.producao import service as producao


def d(dias):
    return (date.today() + timedelta(days=dias)).isoformat()


def popular(conn):
    """Carrega os dados com o intervalo mínimo (M15) desligado: os dados de exemplo ficam a 20 min
    de distância de propósito, para a M15 poder ser demonstrada depois, e o carregamento não deve falhar."""
    original = agenda.INTERVALO_MINIMO_MINUTOS
    agenda.INTERVALO_MINIMO_MINUTOS = 0
    try:
        return _popular(conn)
    finally:
        agenda.INTERVALO_MINIMO_MINUTOS = original


def _popular(conn):
    if conn.execute("SELECT COUNT(*) FROM conteudo").fetchone()[0]:
        raise SystemExit("O banco já tem conteúdos; nada foi alterado.")
    cs.semear_categorias(conn)
    cat = {c["nome"]: c["id"] for c in cs.listar_categorias(conn)}
    a = cs.criar_conteudo(conn, "Opala 1978 (exemplo)", "Carro fictício para demonstração", cat["Que carro é esse"])
    b = cs.criar_conteudo(conn, "Top 5 clássicos (exemplo)", "Lista fictícia", cat["Top 5"])
    c = cs.criar_conteudo(conn, "Bastidores do encontro (exemplo)", "Fotos fictícias", cat["Bastidores MPM"])
    cs.criar_conteudo(conn, "Ideia solta (exemplo)", "Ainda sem data", cat["E se"])
    cs.adicionar_material(conn, a, "foto", "IMG_0001.jpg (exemplo)")
    cs.adicionar_material(conn, a, "video", "VID_0002.mp4 (exemplo)")
    producao.mudar_estado(conn, b, "em_edicao")
    agenda.agendar(conn, a, d(1), "10:00")
    agenda.agendar(conn, b, d(1), "10:20")   # útil para testar o intervalo mínimo da M15
    agenda.agendar(conn, c, d(-2), "09:00")  # passado e não publicado: aparece como atrasado
    agenda.definir_regra(conn, 6, "encontro da semana (exemplo)", cat["Agenda automotiva"])
    ev = eo.criar_evento(conn, "Encontro de exemplo", d(7), "Organização fictícia",
                         "divulgacao_antecipada", d(5))
    eo.criar_oportunidade(conn, "Loja Exemplo", "instagram", "Divulgar peças (fictício)", "2 posts")
    return ev


if __name__ == "__main__":
    popular(conectar("conteudo.db"))
    print("Dados fictícios carregados em conteudo.db.")
