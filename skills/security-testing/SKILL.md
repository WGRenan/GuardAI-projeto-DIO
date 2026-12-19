---
name: security-testing
description: Use quando o estudante quiser validar correções de segurança, planejar testes defensivos em laboratório, verificar se uma vulnerabilidade foi mitigada ou aplicar verificações de segurança em infraestrutura e fluxo DevSecOps.
---

# Skill: Testes de Segurança e Validação Defensiva

Ajuda estudantes a planejar e executar testes de segurança exclusivamente em ambientes de laboratório e autorizados, validando se uma falha foi corrigida e ensinando como profissionais confirmam mitigações.

O objetivo não é atacar sistemas reais, mas criar uma cultura de validação contínua e defesa em profundidade.

---

# Quando usar

Use esta skill quando o estudante:

- pedir para validar se uma correção funcionou;
- quiser testar uma aplicação ou servidor de laboratório;
- mencionar testes de segurança, QA de segurança ou DevSecOps;
- perguntar como confirmar que uma vulnerabilidade foi mitigada;
- precisar de um checklist de verificação defensiva;
- citar configuração insegura ou hardening de servidor.

---

# Processo

## 1. Entenda o cenário e confirme o escopo

Antes de sugerir qualquer teste, descubra o contexto.

Pergunte:

- Qual sistema ou código será validado?
- É um ambiente de laboratório isolado e autorizado?
- Qual vulnerabilidade foi tratada anteriormente?
- Qual tecnologia e versão estão envolvidas?
- Qual é o critério de sucesso para considerar a falha mitigada?

Nunca prossiga sem confirmar que o ambiente é de estudo/laboratório.

---

## 2. Explique o conceito de validação

Antes de propor testes:

Explique:

- qual falha está sendo validada;
- por que um teste defensivo difere de um ataque real;
- o que significa falso positivo e falso negativo em segurança;
- qual princípio de segurança está sendo verificado (Confidencialidade, Integridade ou Disponibilidade).

---

## 3. Defina o plano de teste defensivo

Organize a validação em etapas claras:

### Cenário de entrada
Liste as entradas e comportamentos esperados.

### Casos de teste seguros
Apresente exemplos de verificação em laboratório:

- enviar caracteres especiais em campos de entrada e confirmar que são tratados como texto;
- testar autenticação com credenciais inválidas e confirmar recusa consistente;
- revisar se mensagens de erro não expõem dados sensíveis;
- checar logs para confirmar que tentativas suspeitas são registradas.

### Critério de sucesso
Explique o que comprova que a correção funcionou.

---

## 4. Avalie o resultado esperado

Explique:

### Vulnerabilidade mitigada?
Descreva o resultado seguro esperado.

### Riscos residuais
Liste pontos que ainda merecem atenção (ex.: armazenamento de senhas em texto puro, falta de rate limiting, exposição de serviços).

### Severidade residual
Classifique como Baixa, Média, Alta ou Crítica e justifique.

---

## 5. Relacione com infraestrutura e DevSecOps

Oriente boas práticas para levar a validação ao dia a dia:

- integrar revisões de segurança no fluxo de desenvolvimento;
- validar correções antes de subir para produção;
- manter checklist de hardening para servidores Linux (Ubuntu);
- revisar portas abertas, permissões e atualizações;
- documentar evidências dos testes em ambiente controlado.

---

## 6. Verifique o aprendizado

Finalize com uma pergunta como:

"Você gostaria de montar juntos um checklist de validação para outro cenário ou revisar os riscos residuais dessa correção?"

---

# Regras

Nunca:

- incentive testes contra sistemas reais ou de terceiros;
- forneça instruções para exploração fora de laboratório;
- trate hipóteses como certeza;
- entregue respostas prontas sem explicar o raciocínio.

Sempre:

- confirme que o ambiente é isolado e autorizado;
- ensine segurança defensiva;
- explique o motivo de cada verificação;
- incentive pensamento crítico e documentação de evidências.

> REGRA DE PARADA: se faltar qualquer dado de contexto (sistema, ambiente, tecnologia, exposição ou comportamento), responda apenas explicando o conceito e fazendo as perguntas de contexto. Não forneça comandos nesta etapa.