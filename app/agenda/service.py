"""Módulo de Agenda e Publicações (H03, H04, RN03, M15)."""
import os
from datetime import date, datetime, timedelta
from app.agenda.politicas import IntervaloMinimo, LimiteDiario
from app.producao import service as producao

LIMITE_DIARIO = 2           # RN03 (informado pelo cliente)
BLOQUEAR_NO_LIMITE = False  # cliente definiu: o sistema apenas AVISA
DIAS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]
_REGRA_RECORRENTE = None    # (dia_semana: int, titulo: str)


def ler_intervalo(env):
    """M15: lê N (minutos) da variável INTERVALO_MINIMO_MINUTOS; vazio = 0 (regra desligada)."""
    bruto = (env.get("INTERVALO_MINIMO_MINUTOS") or "0").strip()
    try:
        n = int(bruto)
    except ValueError:
        n = -1
    if n < 0:
        raise ValueError("INTERVALO_MINIMO_MINUTOS deve ser um número inteiro de minutos (0 ou mais)")
    return n


INTERVALO_MINIMO_MINUTOS = ler_intervalo(os.environ)


def politicas():
    """Estratégias de agendamento ativas (padrão Strategy; ver politicas.py)."""
    return [
        LimiteDiario(LIMITE_DIARIO, bloquear=BLOQUEAR_NO_LIMITE),
        IntervaloMinimo(INTERVALO_MINIMO_MINUTOS),
    ]


def _validar(data, hora):
    try:
        datetime.strptime(data, "%Y-%m-%d")
        datetime.strptime(hora, "%H:%M")
    except (ValueError, TypeError):
        raise ValueError("Use data AAAA-MM-DD e hora HH:MM")


def agendar(conn, conteudo_id, data, hora):
    _validar(data, hora)
    if producao.consultar_estado(conn, conteudo_id) in producao.ESTADOS_FINAIS:
        raise ValueError("Conteúdo já finalizado não pode ser agendado")
    if conn.execute(
        "SELECT 1 FROM agendamento WHERE data=? AND hora=? AND conteudo_id<>?",
        (data, hora, conteudo_id),
    ).fetchone():
        raise ValueError("Já existe publicação nesse horário; use horários diferentes")
    alertas = [p.verificar(conn, conteudo_id, data, hora) for p in politicas()]
    conn.execute(
        "INSERT OR REPLACE INTO agendamento(conteudo_id,data,hora) VALUES (?,?,?)",
        (conteudo_id, data, hora),
    )
    conn.commit()
    producao.mudar_estado(conn, conteudo_id, "agendado")
    return {"alerta": next((x for x in alertas if x), None)}


def mover(conn, conteudo_id, data, hora=None):
    """Reorganiza a agenda: muda a data (e opcionalmente a hora) de um conteúdo já agendado."""
    atual = conn.execute(
        "SELECT data, hora FROM agendamento WHERE conteudo_id=?",
        (conteudo_id,),
    ).fetchone()
    if atual is None:
        raise LookupError("Conteúdo não possui agendamento para mover")
    hora_final = hora if hora is not None else atual["hora"]
    return agendar(conn, conteudo_id, data, hora_final)


def definir_regra(conn, dia_semana, titulo):
    """Define regra recorrente semanal (dia_semana 0..6 e título não vazio)."""
    global _REGRA_RECORRENTE
    if (
        not isinstance(dia_semana, int)
        or isinstance(dia_semana, bool)
        or not (0 <= dia_semana <= 6)
    ):
        raise ValueError("Dia da semana deve ser inteiro entre 0 e 6")
    if not isinstance(titulo, str) or not titulo.strip():
        raise ValueError("Título da regra deve ser um texto não vazio")
    _REGRA_RECORRENTE = (dia_semana, titulo.strip())


def sugestoes(conn, dias=7, inicio=None):
    """Gera sugestões de datas para a regra recorrente ainda não agendadas."""
    if _REGRA_RECORRENTE is None:
        return []
    dia_semana, titulo = _REGRA_RECORRENTE
    data_base = inicio if isinstance(inicio, date) else date.today()
    agendadas = {
        r["data"]
        for r in conn.execute("SELECT DISTINCT data FROM agendamento").fetchall()
    }
    resultado = []
    for offset in range(dias):
        atual = data_base + timedelta(days=offset)
        iso = atual.isoformat()
        if atual.weekday() == dia_semana and iso not in agendadas:
            resultado.append({
                "data": iso,
                "dia": DIAS[dia_semana],
                "titulo": titulo,
            })
    return resultado


def listar_agenda(conn):
    """Lista os itens agendados ordenados por data e hora."""
    hoje = date.today().isoformat()
    rows = conn.execute(
        """
        SELECT a.conteudo_id,
               a.data,
               a.hora,
               c.titulo,
               c.estado
        FROM agendamento a
        LEFT JOIN conteudo c ON c.id = a.conteudo_id
        ORDER BY a.data ASC, a.hora ASC, a.conteudo_id ASC
        """
    ).fetchall()
    itens = []
    for r in rows:
        item = dict(r)
        item["atrasado"] = bool(item.get("data") and item["data"] < hoje and item.get("estado") != "publicado")
        itens.append(item)
    return itens


def pendentes(conn):
    """Lista conteúdos pendentes (ainda não agendados e não finalizados)."""
    rows = conn.execute(
        """
        SELECT c.*
        FROM conteudo c
        WHERE c.id NOT IN (SELECT conteudo_id FROM agendamento)
          AND COALESCE(c.estado, '') NOT IN ('agendado', 'publicado')
        ORDER BY c.id ASC
        """
    ).fetchall()
    return [dict(r) for r in rows]