# Declaração de uso de IA — Etapa 4 (versão atualizada)

> Itens com [confirmar] dependem de Bruno e Pablo. Não marquem o que não aconteceu. Planos informados pelo grupo: ChatGPT Free e Gemini Free; o **modelo exato de ambos não foi informado** e não foi inventado. **Claude (Anthropic) também foi usado** — ele produziu os patches, os testes, o LEIAME e os guias desta etapa, e o uso está registrado nesta conversa. Por isso ele consta aqui. Não retirem: uma declaração sem ele seria falsa, e o professor já apontou inconsistência desse tipo antes.

## Versão curta (entregas e relatório individual)
**( X ) Houve uso de ferramentas de IA generativa nesta entrega.**

| Ferramenta e versão | Finalidade | Parte do trabalho | O que NÃO foi feito com IA |
|---|---|---|---|
| ChatGPT, plano gratuito (Free); modelo exato não confirmado | Esclarecer dúvidas, orientar, analisar, organizar, elaborar e revisar materiais do projeto | Documentação e planejamento [confirmar etapas] | Entrevistas, observação do cliente, decisões finais, validação com o cliente |
| Gemini, plano gratuito; modelo exato não confirmado | Tirar dúvidas e auxiliar durante o desenvolvimento | [confirmar partes] | Entrevistas, decisões finais, validação com o cliente |
| Claude (Anthropic); modelo informado pela própria ferramenta: Claude Sonnet 5.5 [confirmar na interface] | Auditoria do repositório; elaboração e revisão de documentação (LEIAME, ADR-004, guias, roteiros, modelos de ata e relatório, declaração de IA); **geração de código e testes**: M15 (intervalo mínimo e variável de ambiente), padrão Strategy, script de dados fictícios e configuração do pipeline (build e cobertura), entregues como patches; orientação passo a passo de Git e GitHub | Etapa 4 (código, testes, pipeline e documentos de apoio); Etapa 3 (código, testes e documentação do Incremento 1) | Entrevistas e reunião com o cliente; validação de requisitos; aplicação dos patches, commits, PRs e revisões; execução dos testes no ambiente do grupo e no Actions; **[confirmar se o grupo, e não a IA, produziu a análise de impacto, a retrospectiva e as partições do plano de testes desta etapa — regra do professor]** |

## Versão completa — CRediT-IA (https://periodicos.ufop.br/virtualiajournal/credit-ia)
**Declaração de uso.** Houve utilização de ferramentas de Inteligência Artificial generativa na elaboração deste trabalho.

**Ferramentas e versões:** ChatGPT (plano gratuito; modelo não confirmado); Gemini (plano gratuito; modelo não confirmado); Claude (Anthropic; modelo informado como Claude Sonnet 5.5 [confirmar]).

**Finalidade do uso:**
- ( X ) Revisão linguística ou gramatical.
- ( ) Tradução.
- ( ) Transcrição de áudio.
- ( X ) Geração ou complementação de código (M15, Strategy, script de dados fictícios).
- ( X ) Código de testes (testes da M15 e do Strategy).
- ( X ) Configuração do pipeline (build, cobertura e artefato).
- ( X ) Outra: esclarecimento de dúvidas, orientação sobre Git e GitHub, análise e organização do projeto, elaboração e revisão de documentação, roteiros de vídeo e modelos de ata e relatório.

**Etapa e parte do trabalho:** ver a tabela por etapa.

**Limites do uso:** a IA não realizou entrevistas nem a revisão com o cliente, não validou requisitos, não aplicou patches, não abriu nem revisou pull requests e não executou testes no ambiente do grupo nem no GitHub Actions. Os resultados de testes e cobertura citados nas entregas vêm das execuções do grupo e do pipeline; números obtidos pela IA em seu próprio ambiente são identificados como tal. Sobre a análise de impacto, a retrospectiva e as partições do plano de testes da Etapa 4: [descrever com verdade quem produziu cada uma e como a IA foi ou não usada].

**Declaração de responsabilidade humana.** As decisões intelectuais, conceituais, argumentativas e interpretativas do trabalho são dos autores. Todo conteúdo assistido por IA foi criticamente revisado por nós, e assumimos plena responsabilidade ética, acadêmica e intelectual pelo trabalho entregue.

## Tabela de uso por etapa
| Etapa | Uso conhecido | Fonte | Situação |
|---|---|---|---|
| 1 e 2 | ChatGPT Free (dúvidas, organização e revisão de materiais) | informado pelo grupo | [confirmar partes e se houve Claude] |
| 3 | Claude: código, testes e documentação do Incremento 1; estimativas, retrospectiva e plano de testes atribuídos ao assistente (o professor apontou como vedado) | `docs/12`, avaliação da Etapa 3 | registrado |
| 3 e 4 | Gemini Free (dúvidas e auxílio no desenvolvimento) | informado pelo grupo | [confirmar partes] |
| 4 | Claude: auditoria, M15, Strategy, pipeline, script, documentos e orientação | esta conversa | registrado acima |

## Onde inserir
Salve este conteúdo no repositório como **novo arquivo** `docs/19-declaracao-uso-ia-etapa4.md` (não substitua `docs/12`, que contém também a declaração de contribuição) e acrescente uma linha no início do Template 13 de `docs/12`: "Atualizada na Etapa 4: ver `19-declaracao-uso-ia-etapa4.md`". Além disso, cole a versão curta no fim de cada entrega do Moodle: no fim de cada entrega e do relatório individual (**curta**) e no relatório final (**completa**). Cada integrante preenche o relatório individual com o **seu** uso.
