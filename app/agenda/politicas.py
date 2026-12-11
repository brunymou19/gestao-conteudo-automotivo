"""Padrão Strategy: cada política de agendamento é uma estratégia intercambiável.
Contrato: verificar(conn, conteudo_id, data, hora) levanta ValueError para recusar
ou devolve um texto de alerta (aviso sem bloqueio) ou None."""


def _minutos(hora):
    h, m = hora.split(":")
    return int(h) * 60 + int(m)


class LimiteDiario:  # RN03
    def __init__(self, limite, bloquear=False):
        self.limite, self.bloquear = limite, bloquear

    def verificar(self, conn, conteudo_id, data, hora):
        ja = conn.execute("SELECT COUNT(*) n FROM agendamento WHERE data=? AND conteudo_id<>?",
                          (data, conteudo_id)).fetchone()["n"]
        if ja < self.limite:
            return None
        if self.bloquear:
            raise ValueError(f"Limite de {self.limite} publicações por dia atingido em {data}")
        return f"Atenção: já há {ja} publicações em {data} (limite {self.limite})."


class IntervaloMinimo:  # M15
    def __init__(self, minutos):
        self.minutos = minutos

    def verificar(self, conn, conteudo_id, data, hora):
        if self.minutos <= 0:
            return None
        rows = conn.execute("SELECT hora FROM agendamento WHERE data=? AND conteudo_id<>?",
                            (data, conteudo_id))
        for r in rows:
            if abs(_minutos(r["hora"]) - _minutos(hora)) < self.minutos:
                raise ValueError(f"Intervalo mínimo de {self.minutos} minutos "
                                 f"entre publicações no mesmo dia (conflito com {r['hora']})")
        return None