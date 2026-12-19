from datetime import datetime, timedelta

diasSemana = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]
disponibilidade = {0: [(8, 11)], 1: [(8, 11), (14, 17)], 2: [(8, 11)], 3: [(8, 11)], 4: [(8, 11)], 5: [(8, 11)]}

hoje = datetime.today().date()
horariosLivres = []

for i in range(14):
    data = hoje + timedelta(days=i)
    if data.weekday() in disponibilidade:
        for inicio, fim in disponibilidade[data.weekday()]:
            horariosLivres.append(
                {"data": data, "dia": diasSemana[data.weekday()], "inicio": inicio, "fim": fim}
            )

def imprimirDisponibilidades(): # imprime as disponibilidades
    for bloco in horariosLivres:
        print(f"{bloco['dia']}, {bloco['data'].strftime('%d/%m/%Y')}: das {bloco['inicio']}h às {bloco['fim']}h")

tarefas = [
    {"nome": "Estruturar o estudo dos projetos pessoais", "duracao": 2, "prazo": "24/12/2026"},
    {"nome": "Estruturar o estudo de xadrez", "duracao": 2, "prazo": "31/12/2026"},
    {"nome": "Estruturar o estudo a IC", "duracao": 1, "prazo": "31/12/2026"}
]

for tarefa in tarefas:
    tarefa["prazo"] = datetime.strptime(tarefa["prazo"], "%d/%m/%Y")
tarefas.sort(key=lambda t: t["prazo"])

for tarefa in tarefas:
    encaixou = False
    for bloco in horariosLivres:
        cabeNoTempo = tarefa["duracao"] <= bloco["fim"] - bloco["inicio"]
        antesDoPrazo = bloco["data"] <= tarefa["prazo"].date()
        if cabeNoTempo and antesDoPrazo:
            print(f"'{tarefa['nome']}' cabe {bloco['dia']} ({bloco['data'].strftime('%d/%m')}) das {bloco['inicio']}h às {bloco['inicio']+tarefa['duracao']}h")
            bloco["inicio"] += tarefa["duracao"]
            encaixou = True
            break
    if not encaixou:
        print(f"'{tarefa['nome']}' não coube em nenhum dia")

        
    




