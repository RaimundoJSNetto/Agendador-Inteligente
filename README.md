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

**Em andamento**

Objetivo: construir um agendador funcional, com suporte a atividades avulsas, projetos, disponibilidade editável, persistência e replanejamento.

### 1. Estrutura de dados e gerenciamento de atividades e projetos

Objetivo: estabelecer uma estrutura consistente para representar atividades, projetos e suas relações.

**1.1. Cadastro e identificação**

- [x] Criar atividades e projetos com IDs gerados automaticamente.
- [x] Definir os atributos de atividades e projetos.
- [x] Consultar atividades e projetos pelo ID.
- [x] Criar atividades avulsas.
- [x] Converter os prazos informados em texto (`dd/mm/aaaa`) para objetos `date`.
- [x] Calcular a duração total de um projeto sob demanda, por meio de `duracaoTotal(projeto)`.
- [x] Corrigir a função `imprimirAtividades`.

**1.2. Gerenciamento das relações entre atividades e projetos**

- [x] Fazer os projetos armazenarem apenas os IDs das atividades.
- [x] Adicionar atividades a projetos.
- [x] Impedir que uma atividade pertença a mais de um projeto.
- [x] Remover atividades de projetos sem excluí-las do sistema.
- [x] Reordenar atividades dentro de projetos.
- [x] Implementar `verificarConsistencia()` para validar as associações.
- [x] Testar os principais cenários de inconsistência utilizando `assert`.
- [ ] Detectar IDs repetidos na lista de atividades de um mesmo projeto.
- [ ] Implementar a exclusão de uma atividade, removendo também sua referência do projeto.
- [ ] Implementar a exclusão de um projeto, liberando suas atividades como avulsas.

**1.3. Edição e validação**

- [ ] Criar funções para editar atividades.
- [ ] Criar funções para editar projetos.
- [ ] Atualizar os dados relacionados quando a duração de uma atividade for alterada.
- [ ] Garantir a consistência das associações após as operações de edição.
- [ ] Validar entradas: nome não vazio, duração inteira maior que zero e prioridade entre 1 e 5.
- [ ] Definir o comportamento das operações quando os dados informados forem inválidos.
- [ ] Definir se reordenar uma atividade para sua posição atual será considerado sucesso ou falha.

**1.4. Organização do estado e identificadores**

- [ ] Criar `resetarDados()` para reinicializar o estado em memória durante os testes.
- [ ] Mover a disponibilidade para o estado central do programa.
- [ ] Padronizar a nomenclatura de variáveis e funções.
- [ ] Garantir que os identificadores não sejam reutilizados após a exclusão de registros.

### 2. Revisão da disponibilidade e geração de blocos livres

Objetivo: revisar a estrutura de disponibilidade e garantir que os intervalos gerados representem corretamente os horários em que o usuário pode executar atividades.

**2.1. Estrutura e gerenciamento da disponibilidade**

- [ ] Revisar a representação da disponibilidade semanal.
- [ ] Revisar as operações de adição, remoção, aumento e redução de disponibilidade.
- [ ] Validar intervalos inválidos, duplicados ou sobrepostos.
- [ ] Garantir a consistência dos dados após alterações na disponibilidade.
- [ ] Retirar os `print` das funções de gerenciamento e validação, deixando a apresentação das mensagens sob responsabilidade da interface.

**2.2. Geração dos blocos livres**

- [ ] Gerar blocos de horários com datas reais a partir da disponibilidade semanal.
- [ ] Permitir múltiplos blocos em um mesmo dia.
- [ ] Ignorar horários que já passaram.
- [ ] Permitir informar o horário atual à função de geração, utilizando o horário do sistema como padrão.
- [ ] Garantir que os blocos gerados sejam válidos, não sobrepostos e estejam organizados cronologicamente.
- [ ] Testar diferentes configurações de disponibilidade e datas.
- [ ] Verificar o tratamento de intervalos que terminam à meia-noite.

### 3. Estrutura de alocações

Objetivo: estabelecer como as atividades serão associadas aos intervalos disponíveis durante o planejamento.

- [ ] Definir a estrutura de uma alocação, incluindo ID da atividade, início, término e duração.
- [ ] Armazenar o ID da atividade, em vez de seu dicionário completo.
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

- [ ] Identificar as atividades que não pertencem a projetos.
- [ ] Agendar atividades avulsas nos blocos disponíveis.
- [ ] Respeitar a duração e o prazo de cada atividade.

**4.3. Agendamento de projetos**

- [ ] Identificar as atividades pertencentes a cada projeto.
- [ ] Garantir que as atividades sejam agendadas na ordem definida pelo usuário.
- [ ] Impedir que uma atividade posterior seja agendada antes do término de sua predecessora.
- [ ] Permitir que diferentes projetos sejam planejados simultaneamente.
- [ ] Garantir que atividades de projetos diferentes sejam tratadas de forma independente.

**4.4. Integração do agendamento**

- [ ] Integrar atividades avulsas e atividades de projetos no mesmo planejamento.
- [ ] Garantir que os prazos sejam respeitados.
- [ ] Informar quando uma atividade não puder ser agendada.

### 5. Aprimoramento e validação do agendador

Objetivo: aprimorar o comportamento do algoritmo e garantir que ele funcione de maneira consistente em diferentes situações.

**5.1. Sistema de prioridades**

- [ ] Definir como as prioridades individuais das atividades influenciam a ordem de agendamento.
- [ ] Decidir se os projetos terão prioridade própria ou se somente as prioridades das atividades serão utilizadas.
- [ ] Garantir que as prioridades não violem a ordem interna dos projetos.

**5.2. Distribuição de atividades em vários blocos**

- [ ] Permitir distribuir uma atividade entre diferentes blocos de horário.
- [ ] Controlar o tempo restante de cada atividade durante o agendamento.
- [ ] Garantir que a soma das alocações corresponda à duração original da atividade quando ela estiver completamente planejada.
- [ ] Respeitar os prazos durante a distribuição.
- [ ] Informar quando não houver tempo disponível suficiente para concluir uma atividade.

**5.3. Testes e validação**

- [ ] Organizar os testes em arquivos separados do programa principal.
- [ ] Criar testes para as operações de gerenciamento de atividades e projetos.
- [ ] Criar testes para as operações de disponibilidade.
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

**6.1. Estrutura e serialização**

- [ ] Definir um arquivo `dados.json` com atividades, projetos, disponibilidade, próximos IDs e versão do formato.
- [ ] Salvar atividades e seus atributos.
- [ ] Salvar projetos e seus atributos, preservando os IDs e a ordem das atividades.
- [ ] Salvar a disponibilidade semanal.
- [ ] Salvar o estado de conclusão das atividades.
- [ ] Converter datas para o formato ISO (`aaaa-mm-dd`).
- [ ] Tratar a conversão de chaves numéricas e tuplas da disponibilidade durante a serialização e leitura.
- [ ] Configurar o `.gitignore` para impedir o envio dos dados pessoais ao repositório.

**6.2. Carregamento e validação**

- [ ] Criar o módulo `persistencia.py`, isolando a lógica de JSON.
- [ ] Carregar os dados automaticamente ao iniciar o programa.
- [ ] Restaurar corretamente os próximos identificadores.
- [ ] Executar `verificarConsistencia()` após carregar os dados.
- [ ] Tratar arquivos inexistentes ou corrompidos com mensagens claras.
- [ ] Garantir que os dados carregados preservem a consistência das relações.
- [ ] Gravar em arquivo temporário e renomear após a conclusão da gravação.

### 7. Interface simples no terminal

Objetivo: permitir o acesso às funcionalidades principais do programa sem precisar modificar diretamente o código.

- [ ] Criar um menu simples e interativo.
- [ ] Permitir cadastrar, consultar, editar e excluir atividades.
- [ ] Permitir criar e gerenciar projetos.
- [ ] Permitir visualizar e editar a disponibilidade.
- [ ] Permitir gerar e visualizar o planejamento.
- [ ] Validar as entradas do usuário.
- [ ] Integrar as operações à persistência dos dados.
- [ ] Manter a interface separada da lógica de gerenciamento e agendamento.

### 8. Replanejamento de atividades e projetos

Objetivo: permitir que o usuário modifique seu planejamento e gere novas alocações a partir dos dados atualizados.

- [ ] Definir como uma atividade será marcada como concluída.
- [ ] Considerar somente as atividades pendentes na geração de um novo planejamento.
- [ ] Permitir modificar atividades e projetos por meio da interface.
- [ ] Considerar alterações na duração, no prazo e na prioridade das atividades.
- [ ] Considerar alterações no prazo e na prioridade dos projetos, caso essa funcionalidade seja mantida.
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

- O planejamento é recalculável a partir do estado atual: atividades pendentes, horários disponíveis e data de referência.
- O agendador não altera os dados recebidos. A mesma entrada deve produzir o mesmo planejamento.
- As atividades e os projetos armazenam os dados permanentes; o planejamento, composto por alocações, é um resultado separado e descartável.
- Uma atividade pode ser avulsa ou pertencer a um único projeto.
- Os projetos armazenam os IDs de suas atividades, preservando a ordem definida pelo usuário.
- A duração total de um projeto é calculada a partir das durações de suas atividades, não armazenada como um valor independente.
- Os prazos são representados internamente por objetos `date`, sem informação de horário.
- A prioridade individual varia de 1 a 5. A utilização de uma prioridade própria para projetos ainda será definida.
- O acompanhamento das atividades utiliza um estado de conclusão, sem exigir o registro do progresso em minutos.
- As alocações armazenam os IDs das atividades, não seus dicionários completos.
- O agendamento utiliza uma heurística gulosa. Ela é rápida e adequada ao objetivo do projeto, mas não garante a solução ótima.
- O tempo é armazenado em minutos inteiros.
- A persistência utiliza JSON, com datas no formato ISO e identificadores que não são reutilizados após exclusões.

### Convenções de implementação

- Funções de consulta retornam `None` quando o registro procurado não existe.
- Operações de alteração retornam `True` quando executadas e `False` quando não podem ser realizadas.
- Dados inválidos fornecidos durante a criação ou edição devem produzir um erro claramente definido, preferencialmente `ValueError`.
- A lógica de negócio não deve depender de `print` ou da interação direta com o usuário.
- Os testes devem ser mantidos separados do ponto de entrada do programa.