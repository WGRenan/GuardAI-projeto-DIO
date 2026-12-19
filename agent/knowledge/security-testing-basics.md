# Fundamentos de Testes de Segurança e Validação Defensiva

## Teste defensivo

Teste defensivo é a verificação planejada de que um sistema se comporta de forma segura diante de entradas inesperadas, sem causar dano e apenas em ambiente autorizado de laboratório.

## Validação de correção

Depois de corrigir uma vulnerabilidade, é necessário testar novamente o cenário para confirmar que a falha não ocorre mais e que a funcionalidade continua íntegra.

## Falso positivo e falso negativo

- Falso positivo: o teste aponta falha onde não existe.
- Falso negativo: o teste não detecta uma falha que ainda está presente.

## Checklist de validação em aplicações web

- entradas tratadas como dados e não como comandos;
- mensagens de erro genéricas, sem vazar detalhes internos;
- senhas armazenadas com hash forte (Argon2id, bcrypt ou PBKDF2);
- autenticação com bloqueio progressivo ou rate limiting;
- logs de eventos de segurança sem dados sensíveis.

## Hardening básico de servidor Linux de laboratório (Ubuntu)

- manter pacotes atualizados;
- usar autenticação por chave SSH e desabilitar login direto de root;
- aplicar firewall restringindo portas expostas;
- seguir princípio do menor privilégio;
- monitorar logs de autenticação e serviços.

## DevSecOps

Prática de incorporar verificações de segurança em todas as etapas do desenvolvimento, desde a revisão de código e análise estática até testes de validação antes da produção.

## Referências conceituais

- OWASP Top 10 (categorias de riscos em aplicações web);
- MITRE ATT&CK (técnicas adversárias usadas para mapear defesa);
- Tríade CID: Confidencialidade, Integridade e Disponibilidade.