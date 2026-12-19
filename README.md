# Agendador Inteligente

Programa em Python que distribui tarefas pelos meus horários livres, respeitando duração e prazo.

## Por que criei
Gosto de organizar meus projetos e atividades, mas a organização pode ficar complexa e demorada para um grande volume de afazeres. Este projeto nasceu como uma forma de acelerar o processo e para resolver esse problema.

## Como funciona hoje
- Recebe uma lista de tarefas (nome, duração em horas e prazo)
- Recebe os blocos de horário livre da semana
- Ordena as tarefas por prazo
- Encaixa cada tarefa no primeiro bloco em que ela cabe e mostra o horário
- Avisa quando uma tarefa não cabe em nenhum bloco

## Como rodar
`python Agendador.py`

## Próximos passos
- Usar datas reais nos blocos e respeitar os prazos
- Entender tarefas escritas em linguagem natural com IA
- Exportar o resultado para o calendário