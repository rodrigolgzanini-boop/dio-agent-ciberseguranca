# DIO Agent · Mentoria em cibersegurança

Como saber se a correção de um login realmente funcionou? Neste laboratório, o nome fictício **D'Ávila** revela uma falha que passaria despercebida num teste só com “Ana”. A revisão também encontrou um ponto cego nos testes de senha. A [conversa com o agente](evidencias/conversas.md) mostra como isso mudou o código.

Esta especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) usa instruções em Markdown, sem treinar um modelo. O objetivo é praticar decisões de segurança que um iniciante consiga justificar em uma entrevista, da primeira pergunta à verificação da correção.

![Resultados do laboratório de login e dos testes dos mentores](evidencias/resultado.svg)

[Conversas e análise](evidencias/conversas.md) · [Saída dos testes](evidencias/testes.txt) · [Leitura no Hermes](evidencias/hermes.txt) · [Instalação dos plugins](evidencias/plugins.txt)

## Três mentores para três tarefas

| Skill | Quando usar | Primeira mensagem sugerida |
| --- | --- | --- |
| [AppSec](skills/vulnerability-analysis/README.md) | Revisar uma aplicação ou configuração e validar uma correção | Meu servidor Ubuntu de laboratório está exposto à internet. O que faço primeiro? |
| [SOC](skills/blue-team-mentor/README.md) | Investigar um alerta a partir de eventos fictícios ou anonimizados | Cinco falhas seguidas de um sucesso geraram dois alertas no meu laboratório. Isso prova invasão? |
| [Carreira](skills/cyber-career/README.md) | Planejar estudos, montar um portfólio e praticar entrevistas | Tenho quatro horas por semana, Windows e orçamento zero. Quero minha primeira vaga em segurança. Por onde começo? |

Para começar, abra o projeto no Codex ou Hermes e envie uma das mensagens. O mentor usa o contexto disponível. Quando falta uma informação decisiva, faz uma pergunta de cada vez e aguarda.

## Como rodar no terminal do VS Code

Clone o repositório e entre na pasta. Se preferir baixar o ZIP no GitHub, extraia o conteúdo, abra a pasta que contém [AGENTS.md](AGENTS.md) no VS Code e escolha **Terminal → Novo Terminal**.

```powershell
git clone https://github.com/rodrigolgzanini-boop/dio-agent-ciberseguranca.git
cd dio-agent-ciberseguranca
```

### Conversar com o agente

Escolha um dos programas abaixo. Inicie a sessão na raiz do projeto, onde o programa consegue ler as instruções. Em caso de dúvida, comece a mensagem com “Leia o AGENTS.md e atue como DIO Agent”.

| Programa | Preparação | Comando na pasta |
| --- | --- | --- |
| [Hermes](https://hermes-agent.nousresearch.com/docs/) | Siga a instalação oficial e use `hermes model` para escolher um provedor autorizado | `hermes` |
| [Codex](https://developers.openai.com/codex/) | Instale o Codex CLI e entre com sua conta | `codex` |

O laboratório em Python também funciona sozinho, sem conta de IA, máquina virtual ou acesso à rede. As conversas registradas ocorreram no Codex. No Hermes, o teste confirmou que o carregador de contexto encontrou as três linhas do AGENTS.md. Esse teste não fez chamada a modelo.

### Rodar e conferir o laboratório

Use Python 3.12 ou mais recente com SQLite e suporte a `hashlib.scrypt`. O código usa apenas a biblioteca padrão. No PowerShell, execute os dois comandos abaixo. No Linux ou macOS, substitua `py -3` por `python3`.

```powershell
py -3 app.py
py -3 -m unittest -v
```

O resultado esperado é `True` para o nome com apóstrofo, `False` para a senha incorreta e `OK` ao fim dos 11 testes. O [laboratório](laboratorio.py) cria duas contas fictícias com senhas de exercício distintas, usa um banco em memória e descarta os dados ao encerrar. As senhas de demonstração são públicas e exclusivas deste exemplo.

## O que mudou no login

Na [versão inicial](antes/app.py), o nome fornecido pela pessoa entrava no próprio texto da consulta. Um apóstrofo legítimo encerrava a cadeia de caracteres cedo demais. Uma entrada que afete a estrutura da consulta pode alterar qual registro é selecionado. A senha ainda passa por uma verificação separada. O erro observado não demonstra que alguém entrou sem senha.

Na [versão corrigida](app.py), o SQL fica constante. O driver recebe o nome em uma tupla separada. A vírgula em `(nome,)` cria uma tupla de um só item.

```python
registro = banco.execute(
    "SELECT sal, resumo FROM contas WHERE nome = ?", (nome,)
).fetchone()
```

| Verificação | Resultado |
| --- | --- |
| Nome simples | Aceito nas duas versões com a senha correspondente |
| Nome com apóstrofo | Erro reproduzido na primeira versão e login legítimo aceito na segunda |
| Senha trocada entre contas | Recusa nos dois sentidos na versão corrigida |
| Separação de dados e SQL | O teste inspecionou a chamada ao driver para os dois nomes e confirmou o mesmo SQL com parâmetros distintos |

**Conclusão.** A injeção SQL foi mitigada na consulta revisada. Os [testes do login](test_login.py) cobrem essa fronteira. Este exemplo não oferece um serviço web e não avalia sessões, autorização ou segurança de uma aplicação inteira.

A classificação da fraqueza é [CWE-89](https://cwe.mitre.org/data/definitions/89.html). A técnica [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/) seria relevante se uma aplicação exposta ao público fosse explorada para acesso inicial. O exercício local não demonstrou essa situação. Consulte também a [documentação do SQLite no Python](https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries) e o [guia de prevenção da OWASP](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html).

## Melhoria escolhida e arquivos alterados

A melhoria principal é um **relatório comparável em sete campos**. O mentor registra escopo e evidência, mecanismo, impacto, probabilidade, severidade, correção e validação com risco residual. Uma matriz qualitativa explica a prioridade. Quando não há dados suficientes, o agente pede contexto e deixa a classificação em aberto.

| Arquivo | Responsabilidade |
| --- | --- |
| [AGENTS.md](AGENTS.md) e [persona](agent/persona.md) | Encaminhar a conversa e perguntar antes de agir |
| [Base de segurança](agent/knowledge/security-basics.md) | Conceitos, tríade, matriz de risco e boas práticas |
| [Roteiro de AppSec](skills/vulnerability-analysis/SKILL.md) | Analisar, corrigir e verificar novamente |
| [Roteiro de SOC](skills/blue-team-mentor/SKILL.md) | Comparar hipóteses e decidir quando escalar |
| [Roteiro de carreira](skills/cyber-career/SKILL.md) | Transformar uma meta em exercícios com critérios de conclusão |
| [Verificações dos mentores](test_mentores.py) | Conferir cabeçalhos, registro e equivalência das cópias distribuídas |

## Usar os plugins em outros projetos do Codex

Esta pasta já funciona com o AGENTS.md. Para reutilizar os mentores fora dela, o [catálogo local](.agents/plugins/marketplace.json) oferece [appsec-dio](plugins/appsec-dio/.codex-plugin/plugin.json), [soc-dio](plugins/soc-dio/.codex-plugin/plugin.json) e [carreira-cyber](plugins/carreira-cyber/.codex-plugin/plugin.json). Os plugins contêm roteiros e referências em Markdown. Não precisam de serviços externos próprios.

Com o Codex CLI instalado, confira o [instalador opcional](instalar-plugins.ps1) e execute-o na raiz do repositório ou use os comandos equivalentes abaixo.

```powershell
codex plugin marketplace add .
codex plugin add appsec-dio@mentores-dio
codex plugin add soc-dio@mentores-dio
codex plugin add carreira-cyber@mentores-dio
```

Abra uma nova sessão do Codex. Experimente `$vulnerability-analysis`, `$blue-team-mentor` ou `$cyber-career` seguido de sua pergunta. Mantenha a pasta no mesmo local para futuras atualizações do catálogo. Quem editar os roteiros deve atualizar as cópias correspondentes em [plugins](plugins) e rodar a suíte novamente.

## O que o exercício ensinou

Um teste com nome simples passou até na versão problemática. O nome com apóstrofo mostrou o defeito, e a inspeção dos parâmetros explicou por que a correção funciona. A revisão de senhas trouxe outra lição. Com a mesma senha nas duas contas, seria difícil perceber uma troca de registros. Agora o teste cobre esse erro explicitamente.

Para estudar hacking ético, pratique apenas em ambientes próprios ou com autorização expressa e escopo definido. Use dados fictícios, pare se surgirem informações reais e comunique eventuais achados ao responsável em canal privado. A [trilha de quatro semanas](evidencias/conversas.md#4-como-transformar-o-laboratório-em-portfólio) propõe exercícios de segurança defensiva com orçamento zero.
