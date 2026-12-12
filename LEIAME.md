# LEIAME — Sistema de Apoio à Gestão de Conteúdo Automotivo

**SISTEMA:** Sistema de Apoio à Gestão de Conteúdo Automotivo
**CLIENTE:** administrador de uma página de conteúdo automotivo no Instagram (identificado apenas pela função, a pedido dele)
**EQUIPE:** Bruno José Souza; Pablo Gonçalves Barbosa
**DISCIPLINA:** CSI410 — Engenharia de Software II — 2026/2 — Universidade Federal de Ouro Preto (UFOP)

## Sobre o sistema
**Problema:** o administrador da página faz sozinho todo o processo (captar, organizar, editar e publicar). As fotos e vídeos ficam na galeria do celular e são publicados na ordem em que chegam, sem planejamento. Depois de eventos grandes surgem mais de 30 fotos, além de vídeos, e as pendências se acumulam.

**Solução:** aplicação web que centraliza ideias de conteúdo, estados de produção, referências de materiais, agenda de publicações, eventos e oportunidades de parceria.

**Fora do escopo:** o sistema não edita imagens, não armazena os arquivos de foto e vídeo (guarda só referências) e não publica automaticamente no Instagram.

## ACESSO E INSTALAÇÃO

- **Repositório:** https://github.com/brunymou19/gestao-conteudo-automotivo
- **Release:** `v1.0`, na página de Releases do repositório: https://github.com/brunymou19/gestao-conteudo-automotivo/releases (o `.zip` da versão está anexado à release)
- **Sistema implantado:** não há implantação na internet. A execução é **local**: depois da instalação, o comando único é `python run.py`.
- **Requisitos de software:** Python 3.12 ou superior (o pipeline usa 3.12), `pip` e um navegador. Flask e pytest são instalados pelo `requirements.txt`.
- **Requisitos de hardware:** nenhum requisito especial; qualquer computador que rode Python e um navegador.

### Passo a passo (Windows PowerShell; em Linux/macOS use `python3` se necessário)
1. Baixe o `.zip` anexado à release `v1.0` (ou use **Code → Download ZIP** no repositório) e extraia em uma pasta.
2. Abra um terminal **dentro da pasta que contém `run.py`**. Atenção: o ZIP do GitHub cria uma pasta dentro de outra (`gestao-conteudo-automotivo-main\gestao-conteudo-automotivo-main`); entre na pasta interna e confira com `dir run.py` (PowerShell) ou `ls run.py` (Linux/macOS).
3. Instale as dependências: `pip install -r requirements.txt`
4. Crie o administrador (você escolhe o usuário e uma senha de pelo menos 8 caracteres): `python criar_admin.py`
5. *(Opcional)* carregue **dados fictícios** de demonstração: `python popular_demo.py`
6. Inicie o sistema: `python run.py`
7. Abra http://127.0.0.1:5000 no navegador e entre com o usuário criado no passo 4.

### Banco de dados e configuração
- O banco é um arquivo **SQLite** chamado `conteudo.db`, criado automaticamente na pasta de execução (não vai para o repositório).
- **Variáveis de ambiente (todas opcionais):**
  - `INTERVALO_MINIMO_MINUTOS`: intervalo mínimo entre publicações do mesmo dia (mudança M15). Padrão `0` (desligado). Valor inválido (texto ou negativo) impede o início e mostra o erro.
  - `SECRET_KEY`: chave da sessão de login; se ausente, é gerada a cada execução (o login expira ao reiniciar).
- **Reiniciar os dados:** feche o sistema (Ctrl+C), apague `conteudo.db`, rode `python criar_admin.py` de novo e, se quiser, `python popular_demo.py`.
- **Backup:** `python backup.py` (copia o banco para a pasta `backups/`; não copia fotos e vídeos).

## COMO EXECUTAR OS TESTES
- Comando: `python -m pytest`
- Com cobertura (o mesmo que o pipeline executa): `python -m pytest --cov=app --cov-report=term-missing --cov-fail-under=85`
- **Resultado esperado: todos os testes passam.** Número de testes da versão `v1.0`: **48 testes aprovados** (48 passed). Cobertura total registrada: **94,40%**.
- **Pipeline (GitHub Actions):** https://github.com/brunymou19/gestao-conteudo-automotivo/actions. A cada envio ele instala as dependências, compila os módulos (build), roda os testes com cobertura (falha abaixo de 85%) e guarda o relatório `coverage.xml` como artefato. Para conferir: abra a execução mais recente, veja o job **testes** (passos verdes) e, no fim da página da execução, o artefato `cobertura`.

## COMO TESTAR O SISTEMA

**Histórias implementadas:** H01 a H07. **Mudança implementada da Etapa 4:** M15 (intervalo mínimo entre publicações do mesmo dia).

**Dados fictícios:** `python popular_demo.py` cria conteúdos, materiais, agenda, regra semanal, um evento e uma oportunidade de exemplo (marcados "exemplo"). **Usuários de teste:** não existem; cada avaliador cria o seu no passo 4 da instalação.

**Roteiro sugerido (cerca de 10 minutos):**

| História | O que fazer | Resultado esperado |
|---|---|---|
| H01 | Em "Nova ideia / conteúdo", registre um título e escolha uma editoria. Tente registrar com o título vazio. | O conteúdo nasce como "ideia". Título vazio é recusado. |
| H02 | Em "Conteúdos", mude o estado de um item. | O estado muda. Agendar muda para "agendado". |
| H07 | Em um conteúdo, clique em "+ material" e informe uma referência (nome do arquivo, pasta ou link). Depois remova. | A referência aparece e some. Não há upload de arquivos. |
| H03 | Em "Conteúdos", escolha data e hora e clique em "Agendar". Agende 3 itens no mesmo dia. Tente repetir um horário. Mude a data pelo campo do item ou arrastando. | O 3º item no dia gera **aviso** (não bloqueia). Horário repetido é recusado. A agenda mostra os próximos 14 dias. |
| H04 | Veja na agenda o item de data passada (nos dados fictícios). | Aparece "⚠ atrasado". |
| RN10 | Em "Regras semanais", escolha um dia, escreva a descrição e salve. | A regra aparece na lista; a agenda mostra a sugestão no dia, até haver publicação. |
| H05 | Em "Eventos", registre um evento e clique em "Agendar publicação". | Surge o conteúdo "Evento: ..." na editoria "Agenda automotiva". |
| H06 | Em "Oportunidades", registre uma e mude a situação. | A situação é atualizada. |
| Acesso | Clique em "Sair" e abra http://127.0.0.1:5000 de novo. | O sistema pede login. |

**Testar a M15 (intervalo mínimo):** por padrão a regra vem **desligada**. Para ligar, defina a variável **antes** de iniciar o sistema: PowerShell `$env:INTERVALO_MINIMO_MINUTOS=30; python run.py`; Prompt de Comando `set INTERVALO_MINIMO_MINUTOS=30` e depois `python run.py`; Linux/macOS `INTERVALO_MINIMO_MINUTOS=30 python run.py`. Com os dados fictícios há publicações às 10:00 e 10:20 em um mesmo dia (amanhã): agendar outro item às 10:25 nesse dia é **recusado** (a mensagem informa o intervalo exigido); às 10:50 é **aceito**, com o aviso do limite diário. O valor 30 é apenas um exemplo de demonstração.

## ARQUITETURA E ORGANIZAÇÃO
Monólito modular em Flask, com cinco módulos em `app/`, cada um com `service.py` (regras de negócio) e a API/telas em `app/__init__.py` e `app/templates/`:

| Módulo | Pasta | Responsabilidade |
|---|---|---|
| Conteúdo | `app/conteudo` | ideias, editorias e referências de materiais |
| Produção | `app/producao` | estados do fluxo de produção |
| Agenda e Publicações | `app/agenda` | agenda, atrasos, regras semanais, sugestões; `politicas.py` reúne as **políticas de agendamento** (padrão Strategy: limite diário e intervalo mínimo) |
| Eventos e Oportunidades | `app/eventos_oportunidades` | solicitações de eventos e parcerias |
| Usuário e Acesso | `app/acesso` | login do administrador (senha com hash) |

**Estrutura de diretórios:**
```
app/            código da aplicação (módulos acima, db.py, templates/)
tests/          testes automatizados (pytest)
docs/           documentação técnica, ADRs (docs/adr/), registro de mudanças
.github/        workflow do GitHub Actions (testes.yml)
run.py          inicia o sistema
criar_admin.py  cria o administrador
popular_demo.py carrega dados fictícios de demonstração
backup.py       copia de segurança do banco
requirements.txt
```
**Documentação técnica:** pasta `docs/` (plano, histórias, regras de negócio, cenários de qualidade, riscos, módulos, padrão de projeto, registro de mudanças, plano de testes) e `docs/adr/` (decisões de arquitetura ADR-001 a ADR-004).

## LIMITAÇÕES CONHECIDAS
- Não há upload de fotos e vídeos (só referências), nem publicação automática no Instagram, nem edição de imagens ou uso de IA.
- Não há priorização automática de conteúdos (RN05).
- Login sem limite de tentativas, sem recuperação de senha e sem HTTPS; o `run.py` roda em modo de desenvolvimento e deve ser usado apenas localmente.
- Backup manual; ele não copia os arquivos de foto e vídeo.
- Arrastar na agenda pode não funcionar em telas de toque; o campo de data de cada item é a alternativa.
- O intervalo mínimo da M15 é configurado por variável de ambiente, sem tela de configuração; o valor ideal ainda **não foi validado com o cliente**.
- Situações das oportunidades e nomes dos tipos de evento são valores provisórios.
- A interface não foi avaliada em celular real nem formalmente avaliada pelo cliente (a reunião de avaliação ainda não ocorreu até esta versão).

## DECLARAÇÃO DE USO DE IA
Foram usadas ferramentas de IA generativa (ChatGPT, Gemini e Claude) no desenvolvimento e na documentação deste projeto. A declaração completa está em `docs/19-declaracao-uso-ia-etapa4.md`.

## CONTATO
- Bruno José Souza: brunojsouza19@gmail.com
- Pablo Gonçalves Barbosa: pablogb-2@hotmail.com
