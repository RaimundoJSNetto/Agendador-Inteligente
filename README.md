# Agendador Inteligente

Programa em Python que distribui atividades pelos meus horários livres, respeitando duração e prazo.

## Por que criei

Gosto de organizar meus projetos e atividades, mas a organização pode ficar complexa e demorada para um grande volume de afazeres. Este projeto nasceu como uma forma de acelerar o processo e para resolver esse problema.

## Visão

O objetivo final é conversar com o agendador em linguagem natural. O usuário escreve algo como "fiz só metade disso, reagende o resto" ou "descobri que antes preciso fazer X", e um modelo de linguagem converte a frase em mudanças no estado do planejamento (resultado do dia, nova atividade, adiamento). A IA entende o texto, e o algoritmo cuida do agendamento.

## Como rodar

`python Agendador.py`

## Roadmap

O projeto é desenvolvido em versões. Cada uma já deve ser utilizável por si só.

### v0 – Protótipo (concluído)
- [x] Atividades com nome, duração e prazo
- [x] Blocos de horário livre gerados com datas reais, a partir de um modelo semanal
- [x] Mais de um bloco de horário por dia
- [x] Atividades ordenadas por prazo
- [x] Encaixe no primeiro bloco em que cabe, respeitando o prazo, com horário de início e fim
- [x] Aviso quando uma atividade não cabe em nenhum bloco

### v1 – Primeira versão utilizável (em andamento)
- [x] Ignorar horários que já passaram
- [x] Tempo guardado em minutos (permite frações como 1h30)
- [x] Atividade com id, nome, duração, prazo, prioridade e projeto
- [x] Plano separado das atividades: cada encaixe é uma alocação (atividade, data, início e fim)
- [x] Usar a prioridade (1 a 5) na ordenação do agendamento
- [ ] Horários livres semanais editáveis (adicionar, remover e modificar)
- [ ] Atividades avulsas e projetos com atividades (seguem a ordem da lista)
- [ ] Atividade dividida em vários blocos, quando necessário
- [ ] Dados salvos em arquivo (JSON)
- [ ] Registrar se o resultado do dia foi satisfatório e replanejar o que não foi cumprido

### v2 – Planejamento mais inteligente
- [ ] Pré-requisitos entre atividades
- [ ] Distribuição automática dos prazos das atividades dentro do prazo do projeto
- [ ] Exceções de disponibilidade por data (dia indisponível, horário extra)
- [ ] Concentração do dia em poucas atividades
- [ ] Aviso quando o tempo restante pode ser insuficiente, com confirmação do usuário
- [ ] Testes automáticos (pytest)

### v3 – Recursos avançados
- [ ] Tags e restrições
- [ ] Criar atividades e projetos a partir de frases em linguagem natural (IA)
- [ ] Interpretar atualizações do dia ("fiz só parte disso", "preciso fazer X antes") e replanejar
- [ ] Exportar o plano para o calendário (.ics)
- [ ] Interface web e deploy

## Decisões de projeto

- O plano é sempre recalculável a partir do estado atual (atividades pendentes, horários e data de hoje). Replanejar é rodar o planejador de novo.
- O agendador não altera os dados que recebe: com a mesma entrada, devolve sempre o mesmo plano.
- A atividade guarda só o que o usuário informa. O plano (as alocações) é um resultado separado, que pode ser descartado e recalculado.
- O acompanhamento diário avalia se o planejado foi satisfatório, sem exigir que o usuário informe o progresso em minutos.
- O agendamento usa uma heurística gulosa. Ela é rápida e boa o suficiente, mas não garante a solução ótima.
- O tempo é guardado em minutos inteiros, para evitar erros de arredondamento.