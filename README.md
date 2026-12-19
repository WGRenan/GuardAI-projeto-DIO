# GuardAI — Especialização do DIO Agent em Cibersegurança

Projeto desenvolvido no desafio da DIO, transformando o **DIO Agent** em um mentor de cibersegurança que analisa vulnerabilidades, valida correções e orienta boas práticas defensivas por meio de arquivos de instrução, conhecimento e skills — **sem treinar modelo**.

---

## 🎯 Especialização dada ao agente (e por quê)

O agente foi especializado com duas habilidades complementares:

1. **`vulnerability-analysis`**: ensina o agente a entender o cenário, explicar o conceito da falha, avaliar impacto, probabilidade e severidade, e orientar a correção de forma didática.
2. **`security-testing`** *(melhoria escolhida)*: orienta a validação defensiva em laboratório, criando planos de teste para confirmar se uma vulnerabilidade foi mitigada, além de noções de hardening de servidor e DevSecOps.

**Por que escolhi essa melhoria?**  
Corrigir sem validar deixa margem para falhas residuais. A skill `security-testing` fecha o ciclo profissional: **analisar → corrigir → validar em ambiente isolado → documentar evidências**.

---

## 📂 Arquivos criados ou alterados

- `skills/vulnerability-analysis/SKILL.md` — roteiro da skill de análise de vulnerabilidades.
- `skills/vulnerability-analysis/README.md` — explicação humana da skill.
- `skills/security-testing/SKILL.md` — roteiro da skill de testes defensivos e validação.
- `skills/security-testing/README.md` — explicação humana da skill de testes.
- `agent/knowledge/security-basics.md` — fundamentos: vulnerabilidade, ameaça, risco, tríade CID e boas práticas.
- `agent/knowledge/security-testing-basics.md` — fundamentos de validação defensiva, falso positivo/negativo, hardening Ubuntu e DevSecOps.
- `agent/persona.md` — persona atualizada para postura de mentor em segurança e mapeamento das skills.
- `AGENTS.md` — tabela de skills atualizada com `vulnerability-analysis` e `security-testing`.
- `agent/app.py` — código vulnerável usado como estudo de caso (SQL Injection) e versão corrigida com consulta parametrizada.

### Estrutura resumida

```text
dio-agent-main/
├── AGENTS.md
├── agent/
│   ├── app.py
│   ├── persona.md
│   └── knowledge/
│       ├── security-basics.md
│       └── security-testing-basics.md
├── skills/
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md
│   │   └── README.md
│   └── security-testing/
│       ├── SKILL.md
│       └── README.md
└── images/
    ├── hermes-pergunta-contexto.png
    └── hermes-plano-defensivo.png
```

---

## ▶️ Como rodar o agente no Hermes

Abra o terminal do VS Code **na raiz do projeto** (onde estão `AGENTS.md`, `agent/` e `skills/`) e execute:

```powershell
hermes
```

> **Importante:** o terminal precisa estar aberto na pasta correta; caso contrário, o Hermes não encontrará `AGENTS.md`, `agent/persona.md` e a pasta `skills/`.

---

## 🧪 Cenários testados e evidências

As imagens do projeto estão na pasta `images/` e demonstram:

1. Código vulnerável em `agent/app.py` com SQL Injection por concatenação (`f-string`).
2. Prompt ao agente solicitando análise como Especialista em AppSec, explicação de exploração, referência à técnica e correção.
3. Aprovação de comando perigoso (*Dangerous Command*) no Hermes durante a validação.
4. Código corrigido com consulta parametrizada (`?`) e recomendação de Argon2id/bcrypt/PBKDF2.
5. Agente conduzindo análise com perguntas de contexto antes de sugerir comandos (ex.: servidor Ubuntu de laboratório).

### Evidências da conversa com o agente

- **Teste 1 — Pergunta de contexto antes de comandos:** ao pedir avaliação de um servidor Ubuntu de laboratório, o agente explicou o conceito (falso positivo/negativo e tríade CID) e perguntou quais serviços estavam expostos antes de sugerir qualquer verificação.  
  **Evidência:** `images/hermes-pergunta-contexto.png`

  ![Hermes perguntando contexto antes de comandos](images/hermes-pergunta-contexto.png)

- **Teste 2 — Plano defensivo e validação de mitigação:** após informar o contexto (VM isolada, portas 22 e 80, app Python/SQLite corrigido), o agente seguiu a skill `security-testing` com critérios de validação, severidade e riscos residuais.  
  **Evidência:** `images/hermes-plano-defensivo.png`

  ![Hermes apresentando plano defensivo](images/hermes-plano-defensivo.png)

---

## ⚠️ Aviso ético

Todos os testes foram realizados exclusivamente em ambiente local de laboratório e com código próprio, sem qualquer interação com sistemas externos ou não autorizados. O material tem fins estritamente educacionais.
