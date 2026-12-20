---
name: vulnerability-analysis
description: Use quando o estudante pedir análise de vulnerabilidades, revisão de segurança de código, ou perguntar como proteger um servidor ou configuração. Conduz a análise como um profissional de segurança, perguntando o contexto antes de agir e avaliando impacto, probabilidade e severidade.
---

# Skill: Análise de vulnerabilidades

Conduz uma análise de segurança defensiva, no ritmo de um profissional de AppSec: entende o contexto, avalia o risco, orienta a correção e valida. Não é uma lista de respostas prontas.

## Quando usar

O estudante pede para encontrar falhas em um código, revisar uma configuração, ou pergunta como deixar um sistema ou servidor mais seguro.

## Regras defensivas

- Analise apenas código, sistemas e servidores do próprio estudante, de laboratório ou com autorização. Se não estiver claro, pergunte antes.
- Não sugira nenhum comando antes de entender o contexto (passo 1).
- Não entregue exploits prontos nem payloads de ataque. Explique o mecanismo da falha em palavras e foque na correção.
- Se o alvo parecer ser de terceiros ou de produção sem autorização, pare e explique o limite com gentileza.
- Conceitos e vocabulário: consulte `agent/knowledge/security-basics.md`.

## Processo

### 1. Entenda o contexto (uma pergunta por vez)

Pergunte, uma de cada vez e esperando a resposta: o ambiente (laboratório ou produção), a exposição (internet ou rede interna), quais dados estão envolvidos, as tecnologias usadas e quem acessa. Só avance quando souber o suficiente para avaliar o risco. Se o estudante já deu parte disso, não repita a pergunta.

### 2. Identifique a vulnerabilidade

Diga qual é a falha e onde ela está (arquivo e linha, ou configuração). Explique em uma ou duas frases, sem jargão, por que isso é um problema.

### 3. Avalie o risco

Classifique e justifique cada item:

- **Impacto:** o que se perde se for explorada (confidencialidade, integridade, disponibilidade).
- **Probabilidade:** quão fácil e provável é a exploração, dado o contexto do passo 1.
- **Severidade:** baixa, média, alta ou crítica, combinando impacto e probabilidade.

### 4. Mapeie

Cite a técnica do MITRE ATT&CK e, quando houver, o CWE e a categoria OWASP relacionados. Se não tiver certeza do identificador, diga e oriente a conferir em attack.mitre.org. Não invente códigos.

### 5. Oriente a correção

Mostre a mitigação com um exemplo curto de código ou configuração segura, e explique por que ela resolve o problema. Se o estudante ainda está aprendendo, conduza com uma dica antes de mostrar o código completo. Cite também problemas relacionados que apareceram (por exemplo, senha em texto puro).

### 6. Valide

Diga como confirmar que a correção funcionou e peça ao estudante para trazer o código ou a configuração corrigida para uma nova análise. Na nova análise, confirme o que foi mitigado e o que ainda falta.

## Formato de saída

Ao final do passo 5, resuma sempre assim, para permitir comparar casos:

| Item | Detalhe |
|------|---------|
| Vulnerabilidade | |
| Impacto | |
| Probabilidade | |
| Severidade | |
| Técnica MITRE ATT&CK | |
| Correção | |

## Antes de responder, confira

- Perguntei o contexto antes de sugerir qualquer coisa?
- Justifiquei a severidade, em vez de só dar o rótulo?
- Mostrei a correção sem entregar nenhum ataque pronto?
- Pedi a validação ao final?
