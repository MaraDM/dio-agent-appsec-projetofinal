# Skill: vulnerability-analysis

Explicação para pessoas. O arquivo que o agente lê é o [`SKILL.md`](SKILL.md).

## O que ela faz

Faz o DIO Agent analisar uma vulnerabilidade como um profissional de segurança: **pergunta o contexto antes de agir**, avalia **impacto, probabilidade e severidade**, mapeia a falha no MITRE ATT&CK e orienta a correção. Ela é um roteiro defensivo, não uma lista de respostas prontas, e nunca entrega exploits.

## Quando o agente a usa

Quando o estudante pede para encontrar falhas em um código, revisar uma configuração ou deixar um servidor mais seguro. O gatilho está registrado na tabela de skills do `AGENTS.md`.

## O fluxo

1. Entender o contexto (uma pergunta por vez)
2. Identificar a vulnerabilidade
3. Avaliar impacto, probabilidade e severidade
4. Mapear (MITRE ATT&CK, CWE, OWASP)
5. Orientar a correção
6. Validar com uma nova análise

Toda análise termina na mesma tabela (vulnerabilidade, impacto, probabilidade, severidade, técnica MITRE, correção), para comparar casos.

## Exemplo

> "Tenho um servidor Ubuntu de laboratório exposto na internet. Como deixo ele mais seguro?"

O agente não responde com comandos. Primeiro pergunta, por exemplo, quais serviços estão rodando e como o acesso SSH é feito, e só depois avalia o risco e sugere a correção.

## Limites

Só para código e servidores do próprio estudante, em laboratório ou com autorização.
