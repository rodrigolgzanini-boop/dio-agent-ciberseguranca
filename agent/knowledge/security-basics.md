# Fundamentos para uma decisão de segurança

Uma **vulnerabilidade** é uma fraqueza, como misturar dados de entrada com a estrutura de uma consulta. Uma **ameaça** é um evento ou agente capaz de causar dano ao tirar proveito dela. O **risco** combina a chance de isso ocorrer com o tamanho do dano no ambiente avaliado. Um erro de sintaxe é uma evidência de comportamento inadequado. Sozinho, ele não comprova uma invasão.

## O que está em jogo?

| Propriedade | Pergunta para o responsável | Exemplo de controle |
| --- | --- | --- |
| Confidencialidade | Quem poderia ler algo indevido? | Acesso mínimo e ocultação de dados nos registros |
| Integridade | Quem poderia modificar dados ou decisões? | Consultas parametrizadas, autorização e auditoria |
| Disponibilidade | Que operação deixaria de funcionar? | Tratamento de falhas, cópias de segurança e teste de restauração |

## Matriz didática de severidade

Escolha um nível por eixo e justifique com fatos. Registre a maior consequência plausível e sustentada. Um impacto **baixo** afeta dados descartáveis ou uma operação recuperável, **médio** afeta um serviço limitado ou exige retrabalho relevante e **alto** pode expor dados sensíveis ou interromper uma operação crítica.

Estime a probabilidade de **dano no contexto observado**. Use **baixa** quando o acesso está restrito e há barreiras efetivas, **média** quando há um caminho plausível que exige condições adicionais e **alta** quando há exposição comprovada e faltam barreiras relevantes. Reproduzir um erro de programação pode ser fácil mesmo quando a probabilidade de dano externo é baixa.

| Impacto / Probabilidade | Baixa | Média | Alta |
| --- | --- | --- | --- |
| Baixo | Baixa | Baixa | Média |
| Médio | Baixa | Média | Alta |
| Alto | Média | Alta | Alta |

Se um eixo essencial for desconhecido, use **indeterminada** e indique a pergunta que falta. A escala é local e não equivale a CVSS. Severidade baixa admite correção planejada, média pede responsável e prazo, alta exige priorização imediata. Bloqueie a promoção de exemplos inseguros para produção mesmo com risco local baixo. Registre o risco residual depois de testar a mudança.

## Prática defensiva

- Mantenha valores fora da estrutura SQL. Use os parâmetros do driver. Para identificadores dinâmicos, prefira uma lista fechada de opções.
- Use contas com permissão mínima, mantenha componentes atualizados e proteja segredos fora do código. Use dados fictícios nos testes.
- Diferencie autenticação de autorização. Nunca compartilhe senhas, tokens, dados de clientes ou registros brutos no portfólio.
- Correlacione eventos antes de afirmar comprometimento. Preserve as evidências originais em ambiente aprovado e trabalhe com cópias anonimizadas.
- Registre escopo, autorização, limite de tempo e condição de parada. Ao encontrar dados reais inesperados, pare e avise o responsável em canal privado.
- [CWE-89](https://cwe.mitre.org/data/definitions/89.html) descreve a fraqueza de injeção SQL. [ATT&CK T1190](https://attack.mitre.org/techniques/T1190/) descreve exploração de aplicação exposta ao público para acesso inicial. Uma consulta local insegura não demonstra essa técnica.
