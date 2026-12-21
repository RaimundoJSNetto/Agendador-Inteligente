# Agendador Inteligente

Programa em Python que distribui atividades pelos horários livres, respeitando duração, prazo e prioridade.

## Por que criei

Gosto de organizar meus projetos e atividades, mas a organização pode ficar complexa e demorada quando existe um grande volume de afazeres. Este projeto nasceu como uma forma de simplificar e acelerar esse processo.

## Visão

O objetivo final é conversar com o agendador em linguagem natural.

O usuário poderá escrever algo como:

- "Fiz só metade disso, reagende o resto."
- "Descobri que antes preciso fazer X."
- "Adicione uma atividade ao meu projeto."
- "Não vou conseguir cumprir o planejamento de hoje."

Um modelo de linguagem interpreta essas mensagens e as converte em alterações no estado do planejamento. O algoritmo determinístico fica responsável por gerar o agendamento.

**A IA entende o que o usuário deseja; o algoritmo cuida da organização do tempo.**

## Como funciona

O sistema trabalha com três conceitos principais:

- **Atividades:** tarefas individuais, com duração, prazo e prioridade. Podem ser avulsas ou pertencer a um projeto.
- **Projetos:** conjuntos ordenados de atividades, com prazo e prioridade próprios.
- **Alocações:** representam quando uma atividade será executada. São resultados do algoritmo, não dados permanentes da atividade.

O planejamento, isto é o conjunto de alocações, pode ser descartado e recalculado sempre que necessário.

## Como rodar

```bash
python main.py
```

---

# Roadmap

## v0 – Protótipo

<ins>Concluído</ins>

Objetivo: validar a lógica básica de distribuição de atividades em horários livres.

- [x] Criar atividades com nome, duração e prazo.
- [x] Gerar blocos de horários livres com datas reais, a partir de um modelo semanal.
- [x] Permitir mais de um bloco de horário por dia.
- [x] Ordenar atividades por prazo.
- [x] Encaixar atividades no primeiro bloco em que couberem, respeitando o prazo.
- [x] Informar horários de início e término das atividades.
- [x] Avisar quando uma atividade não puder ser encaixada.

---

## v1 – Primeira versão utilizável

<ins>Em andamento</ins>

Objetivo: construir um agendador funcional, com suporte a atividades avulsas, projetos, disponibilidade editável e replanejamento.

### 1. Estrutura de dados e gerenciamento de atividades e projetos

Objetivo: estabelecer a estrutura necessária para representar atividades, projetos e suas relações.

**1.1. Cadastro e identificação**

- [x] Criar atividades com IDs gerados automaticamente.
- [x] Criar projetos com IDs gerados automaticamente.
- [x] Definir os atributos de uma atividade: ID, nome, descrição, duração, prazo, prioridade e projeto.
- [x] Definir os atributos de um projeto: ID, nome, descrição, prazo, prioridade, atividades e duração total.
- [x] Consultar atividades pelo ID.
- [x] Consultar projetos pelo ID.
- [x] Criar atividades avulsas, sem associação a projetos.

**1.2. Gerenciamento das atividades de um projeto**

- [x] Adicionar atividades a um projeto.
- [x] Impedir que uma atividade pertença a mais de um projeto.
- [x] Remover atividades de um projeto.
- [x] Reordenar atividades dentro de um projeto.
- [x] Atualizar a duração total do projeto ao adicionar ou remover atividades.
- [x] Testar as operações de associação, remoção e reordenação.

**1.3. Edição e consistência dos dados**

- [ ] Permitir alterar os dados de uma atividade.
- [ ] Permitir alterar os dados de um projeto.
- [ ] Atualizar a duração total do projeto quando a duração de uma atividade for alterada.
- [ ] Garantir que as associações entre atividades e projetos permaneçam consistentes após as operações de edição.

### 2. Revisão da disponibilidade e geração de blocos livres

Objetivo: revisar a estrutura de disponibilidade e garantir que a geração dos blocos livres represente corretamente os horários em que o usuário pode executar atividades.

**2.1. Estrutura da disponibilidade**

- [ ] Revisar a representação dos horários disponíveis na semana.
- [ ] Revisar as operações de adição, remoção, aumento e redução de disponibilidade.
- [ ] Definir e validar as regras para intervalos inválidos, duplicados ou sobrepostos.
- [ ] Garantir a consistência dos dados após alterações na disponibilidade.

**2.2. Geração dos blocos livres**

- [ ] Gerar blocos de horários com datas reais a partir da disponibilidade semanal.
- [ ] Permitir múltiplos blocos em um mesmo dia.
- [ ] Ignorar horários que já passaram.
- [ ] Garantir que os blocos gerados sejam válidos, não sobrepostos e estejam organizados cronologicamente.
- [ ] Testar diferentes configurações de disponibilidade e datas.

### 3. Estrutura de alocações

Objetivo: estabelecer como as atividades serão associadas aos intervalos disponíveis durante o planejamento.

- [ ] Definir a estrutura de uma alocação, incluindo atividade, início, término e duração.
- [ ] Manter as alocações separadas dos dados originais das atividades.
- [ ] Garantir que uma alocação esteja contida em um bloco disponível.
- [ ] Impedir que diferentes alocações ocupem simultaneamente o mesmo intervalo.
- [ ] Garantir a consistência entre a duração da atividade e suas alocações.

### 4. Adaptação do agendador à nova estrutura

Objetivo: adaptar a lógica de agendamento do protótipo para trabalhar com as novas estruturas de atividades, projetos, disponibilidade e alocações.

**4.1. Adaptação da estrutura básica**

- [ ] Revisar o método de agendamento existente.
- [ ] Adaptar suas entradas para receber as novas estruturas de atividades e disponibilidade.
- [ ] Adaptar sua saída para gerar alocações separadas dos dados das atividades.
- [ ] Garantir que o agendador não altere os dados originais recebidos.

**4.2. Agendamento de atividades avulsas**

- [ ] Identificar e reunir as atividades que não pertencem a projetos.
- [ ] Agendar atividades avulsas nos blocos disponíveis.
- [ ] Respeitar a duração e o prazo de cada atividade.

**4.3. Agendamento de projetos**

- [ ] Identificar as atividades pertencentes a cada projeto.
- [ ] Garantir que as atividades de cada projeto sejam agendadas na ordem definida pelo usuário.
- [ ] Impedir que uma atividade posterior seja agendada antes do término de sua predecessora.
- [ ] Permitir que diferentes projetos sejam planejados simultaneamente.
- [ ] Garantir que atividades de projetos diferentes sejam tratadas de forma independente.

**4.4. Integração do agendamento**

- [ ] Integrar atividades avulsas e atividades de projetos no mesmo planejamento.
- [ ] Garantir que o agendador respeite os prazos de todas as atividades.
- [ ] Informar quando uma atividade não puder ser agendada.

### 5. Aprimoramento e validação do agendador

Objetivo: aprimorar o comportamento do algoritmo e garantir que ele funcione de maneira consistente em diferentes situações.

**5.1. Sistema de prioridades**

- [ ] Definir como as prioridades das atividades influenciam a ordem de agendamento.
- [ ] Definir se a prioridade dos projetos será utilizada ou descartada.
- [ ] Garantir que as prioridades não violem a ordem interna dos projetos.

**5.2. Distribuição de atividades em vários blocos**

- [ ] Permitir distribuir uma atividade entre diferentes blocos de horário.
- [ ] Controlar o tempo restante de cada atividade durante o agendamento.
- [ ] Garantir que a soma das alocações corresponda à duração original da atividade.
- [ ] Respeitar os prazos durante a distribuição.
- [ ] Informar quando não houver tempo disponível suficiente para concluir uma atividade.

**5.3. Testes e validação**

- [ ] Testar o agendamento de atividades avulsas.
- [ ] Testar projetos com diferentes quantidades de atividades.
- [ ] Testar vários projetos simultaneamente.
- [ ] Testar atividades avulsas e projetos no mesmo planejamento.
- [ ] Testar diferentes prazos e prioridades.
- [ ] Testar atividades que não possam ser alocadas.
- [ ] Testar diferentes configurações de disponibilidade.
- [ ] Verificar se nenhuma alocação viola a disponibilidade ou se sobrepõe a outra.
- [ ] Verificar se todas as regras de ordenação e duração são respeitadas.

### 6. Persistência dos dados em JSON

Objetivo: garantir que as informações cadastradas permaneçam disponíveis entre diferentes execuções do programa.

- [ ] Definir a estrutura dos arquivos JSON.
- [ ] Salvar atividades e seus atributos.
- [ ] Salvar projetos e seus atributos.
- [ ] Salvar as relações entre atividades e projetos, preservando a ordem das listas.
- [ ] Salvar a disponibilidade semanal.
- [ ] Persistir os identificadores ou reconstruí-los corretamente ao carregar os dados.
- [ ] Carregar os dados automaticamente ao iniciar o programa.
- [ ] Garantir que os dados carregados mantenham a consistência das relações e dos identificadores.

### 7. Interface simples no terminal

Objetivo: permitir o acesso às funcionalidades principais do programa sem precisar modificar diretamente o código.

- [ ] Criar um menu simples e interativo.
- [ ] Permitir cadastrar e consultar atividades e projetos.
- [ ] Permitir gerenciar as atividades de cada projeto.
- [ ] Permitir visualizar e editar a disponibilidade.
- [ ] Permitir gerar e visualizar o planejamento.
- [ ] Validar as entradas do usuário.
- [ ] Integrar as operações à persistência dos dados.

### 8. Replanejamento de atividades e projetos

Objetivo: permitir que o usuário modifique seu planejamento e gere novas alocações a partir dos dados atualizados.

- [ ] Permitir modificar atividades e projetos por meio da interface.
- [ ] Considerar alterações na duração, no prazo e na prioridade das atividades.
- [ ] Considerar alterações no prazo e na prioridade dos projetos.
- [ ] Considerar inclusão, remoção e reordenação de atividades.
- [ ] Considerar alterações na disponibilidade.
- [ ] Descartar as alocações anteriores e gerar um novo planejamento.
- [ ] Garantir que o replanejamento não corrompa os dados originais.
- [ ] Informar quando o novo planejamento não puder acomodar todas as atividades.

---

## v2 – Planejamento mais inteligente

Objetivo: tornar o algoritmo mais flexível e capaz de lidar com restrições e situações mais complexas.

### 1. Distribuição automática dos prazos individuais dos projetos

- [ ] Calcular automaticamente os prazos das atividades de um projeto a partir do prazo final do projeto.
- [ ] Considerar a duração das atividades e a disponibilidade real do usuário.
- [ ] Distribuir os prazos de trás para frente, respeitando a ordem das atividades.
- [ ] Preservar os prazos individuais durante replanejamentos cotidianos.
- [ ] Recalcular os prazos quando houver alterações estruturais no projeto, como inclusão, remoção, reordenação ou mudança de duração.
- [ ] Preservar os prazos das atividades concluídas durante o recálculo.

### 2. Pré-requisitos entre atividades

- [ ] Permitir definir dependências entre atividades.
- [ ] Impedir que uma atividade seja agendada antes da conclusão de seus pré-requisitos.
- [ ] Suportar dependências entre atividades de projetos diferentes.
- [ ] Detectar dependências inconsistentes.

### 3. Exceções de disponibilidade por data

- [ ] Permitir marcar dias específicos como indisponíveis.
- [ ] Permitir adicionar horários extras em datas específicas.
- [ ] Fazer o agendador considerar essas exceções junto à disponibilidade semanal.

### 4. Distribuição mais equilibrada do planejamento

- [ ] Evitar concentrar muitas atividades diferentes no mesmo dia.
- [ ] Considerar a concentração do trabalho em menos atividades por dia.
- [ ] Equilibrar a distribuição sem comprometer prazos e prioridades.

### 5. Análise de viabilidade do planejamento

- [ ] Comparar o tempo disponível com o tempo necessário para concluir as atividades.
- [ ] Calcular a margem de tempo do planejamento.
- [ ] Identificar quando a margem for negativa ou insuficiente.
- [ ] Avisar o usuário quando o tempo disponível não for suficiente.
- [ ] Apresentar alternativas e solicitar confirmação antes de aplicar alterações que tornem o planejamento inviável.

### 6. Testes automatizados

- [ ] Configurar o pytest.
- [ ] Criar testes para as funções de gerenciamento de atividades e projetos.
- [ ] Criar testes para as operações de disponibilidade.
- [ ] Criar testes para o algoritmo de agendamento.
- [ ] Criar testes para persistência e carregamento dos dados.
- [ ] Criar testes para replanejamento e situações de inviabilidade.

---

## v3 – Recursos avançados

Objetivo: tornar o agendador mais inteligente, acessível e integrado a outras ferramentas.

### 1. Tags e restrições

- [ ] Permitir classificar atividades por tags.
- [ ] Definir restrições específicas para atividades.
- [ ] Fazer o agendador considerar essas características ao gerar o planejamento.

### 2. Criação por linguagem natural

- [ ] Permitir criar atividades a partir de frases em linguagem natural.
- [ ] Permitir criar projetos e suas atividades a partir de frases em linguagem natural.
- [ ] Utilizar um modelo de linguagem para interpretar as solicitações.
- [ ] Converter as interpretações em operações estruturadas sobre os dados do programa.

### 3. Acompanhamento e atualização do planejamento com IA

- [ ] Interpretar atualizações diárias, como "fiz só metade disso".
- [ ] Identificar novas atividades e alterações solicitadas pelo usuário.
- [ ] Interpretar mudanças nos pré-requisitos e na ordem das atividades.
- [ ] Converter as mensagens em alterações no estado do planejamento.
- [ ] Recalcular o planejamento após as atualizações.

### 4. Integrações e interface

- [ ] Exportar o planejamento para calendários no formato `.ics`.
- [ ] Criar uma interface web.
- [ ] Disponibilizar o sistema por meio de deploy.

---

## Decisões de projeto

- O plano é sempre recalculável a partir do estado atual: atividades pendentes, horários disponíveis e data atual.
- O agendador não altera os dados que recebe. Com a mesma entrada, deve produzir o mesmo plano.
- A atividade guarda seus dados; o plano, composto por alocações, é um resultado separado e descartável.
- Uma atividade pode ser avulsa ou pertencer a um único projeto.
- A ordem das atividades de um projeto é definida pelo usuário e deve ser respeitada pelo agendador.
- A duração total de um projeto corresponde à soma das durações de suas atividades.
- A prioridade varia de 1 a 5. Quanto maior o valor, maior a prioridade.
- O acompanhamento diário avalia se o planejamento foi satisfatório, sem exigir que o usuário informe o progresso em minutos.
- O agendamento utiliza uma heurística gulosa. Ela é rápida e adequada ao objetivo do projeto, mas não garante a solução ótima.
- O tempo é armazenado em minutos inteiros para evitar erros de arredondamento.