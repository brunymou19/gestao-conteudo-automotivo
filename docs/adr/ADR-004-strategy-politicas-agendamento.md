# ADR-004 — Padrão Strategy aplicado às políticas de agendamento

- **Status:** **Proposto — aguarda ratificação explícita do grupo.** O padrão já está implementado no código (`app/agenda/politicas.py`); este ADR registra a decisão e depende de Bruno e Pablo confirmarem. Texto elaborado com apoio de IA (Claude). Só mudar para "Aceito" depois de preencher a ratificação ao final.
- **Data:** 11/12/2026· **Responsáveis:** Bruno José Souza e Pablo Gonçalves Barbosa
- **Relacionados:** RN03, M15, C01 (modificabilidade), `docs/08-padrao-strategy.md`

## Histórico preservado
A ficha original (`docs/08-padrao-strategy.md`) planejava Strategy para a priorização (RN05), com `EstrategiaPriorizacao`, `PorUrgencia` e `PorCompromisso`. Ela permanece no repositório como histórico. Este ADR propõe **mudar o problema** que o padrão resolve; não apaga o planejamento.

## Contexto
A RN05 nunca foi implementada porque o cliente não validou critérios de priorização (M05 adiada). Já a agenda tem **regras de agendamento que variam**: o limite diário (RN03) funciona de dois jeitos (avisar ou bloquear, constante `BLOQUEAR_NO_LIMITE`) e a M15 acrescentou o intervalo mínimo. Cada regra nova de agendamento mexeria diretamente na função `agendar`.

## Alternativas
1. **Strategy nas políticas de agendamento** — + resolve um problema que existe hoje; + `agendar` não muda quando a regra muda; + cada política é testada isoladamente · − uma classe a mais por regra; − pouco ganho se houvesse uma só política.
2. **Strategy na priorização (RN05)**, como planejado — + atende literalmente à ficha original · − o problema segue hipotético: sem critérios definidos pelo cliente o padrão seria artificial.
3. **Sem padrão (`if/else` em `agendar`)** — + mais simples agora · − cada regra nova aumenta a função e o risco de regressão. Não atende à exigência de padrão.

## Decisão proposta
Aplicar a alternativa 1: `LimiteDiario` e `IntervaloMinimo` em `app/agenda/politicas.py`, com o contrato `verificar(conn, conteudo_id, data, hora)` (levanta `ValueError` para recusar, devolve texto de alerta ou `None`); `agenda.politicas()` devolve as estratégias ativas. A priorização (RN05) fica fora até o cliente validar critérios.

## Consequências
- **Melhora:** nova regra de agendamento = nova classe e uma linha em `politicas()`; as regras ficam dentro do segredo do módulo Agenda.
- **Piora (trade-off):** mais um arquivo e mais indireção; é preciso conhecer o contrato.
- **Mais difícil de mudar depois:** o contrato das estratégias vira acoplamento interno do módulo.

## Como verificar
`tests/test_politicas.py` (4 testes, incluindo o que troca as políticas sem alterar `agendar`), `tests/test_m15.py` e a suíte completa (`python -m pytest`). **Sobre TDD (fatos do histórico do Git):** na M15, o commit com os testes (`02d893e`, 11/12 15:53) precede o da implementação (`edb9c75`, 15:55); verifiquei que nesse commit de testes `tests/test_m15.py` dá 5 falhas e 7 passes, e no commit seguinte passam todos. No Strategy, porém, o commit de implementação (`d1d4ff5`, 10/12 22:43) veio **antes** do commit dos testes (`3905dd8`, 22:45): **não houve TDD nas políticas de agendamento**, e isso não deve ser declarado.

## Observação sobre a quantidade de padrões
Com um só padrão, a observação da avaliação de arquitetura ("menos padrões do que integrantes") continua aberta. Um segundo padrão só deve ser feito se o professor exigir e com problema real (candidato: Repository, para o acoplamento por tabela apontado na revisão de código).

## Ratificação do grupo
- [x ] Bruno José Souza leu, entendeu e concorda. Data: 11/12/2026
- [x ] Pablo Gonçalves Barbosa leu, entendeu e concorda. Data: 11/12/2026
- Alternativa escolhida: ( x) 1  ( ) 2  ( ) outra: ____ · Se for 2 ou outra, **não** aplicar os patches 3a/3b e registrar novo ADR.

