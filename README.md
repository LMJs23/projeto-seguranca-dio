# DIO Agent Mentor — Análise de Vulnerabilidades (DIO)

Especialização do **DIO Agent** para atuar como mentor defensivo de cibersegurança, priorizando contexto, avaliação de impacto, probabilidade e severidade e orientação de correção em vez de respostas diretas sem critério.

## Por que essa especialização
Em vez de despejar comandos ou trechos prontos sem entender o cenário, o agente conduz uma triagem defensiva (AppSec e SecOps), valida o escopo de laboratório e ajuda a corrigir falhas com segurança.

## Arquivos criados e alterados
- `skills/vulnerability-analysis/SKILL.md` — Roteiro da skill com frontmatter (`name` e `description`) e regras defensivas.
- `skills/vulnerability-analysis/README.md` — Documentação da skill para leitura humana.
- `agent/knowledge/security-basics.md` — Fundamentos (vulnerabilidade, ameaça, risco, tríade CID/CIA e boas práticas).
- `agent/persona.md` — Ajustes de postura para perguntar contexto antes de agir.
- `AGENTS.md` — Registro da skill na tabela de skills do agente.
- `app.py` — Exemplo de laboratório com consulta parametrizada (`?`) para mitigação de SQL Injection.

## Como rodar no harness (Hermes)
1. Abra o terminal na raiz do repositório (`projeto-seguranca-dio`).
2. Execute o Hermes conforme a documentação do repositório base para que ele carregue `AGENTS.md`, `agent/persona.md`, `agent/knowledge/security-basics.md` e `skills/vulnerability-analysis/SKILL.md`.

## Melhoria escolhida
Padronização da triagem em **Impacto**, **Probabilidade** e **Severidade** para comparar cenários de laboratório, aliada ao exemplo de consulta parametrizada em `app.py`.

## Evidências e testes (prints)
Adicione aqui as capturas de tela dos seus testes em ambiente controlado:
- Análise do `app.py` vulnerável (SQL Injection, explicação defensiva, MITRE ATT&CK e correção).
- Nova varredura após parametrizar a consulta (confirmando mitigação).
- Conversa de contexto (ex.: servidor Ubuntu de laboratório exposto) mostrando o agente perguntando antes de sugerir comandos.
