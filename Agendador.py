from datetime import datetime, timedelta

def imprimirHorariosLivres(blocos): # imprime as disponibilidades
    for bloco in blocos:
        print(f"{bloco['dia']}, {bloco['data'].strftime('%d/%m/%Y')}: das {formatarMinutos(bloco['inicio'])} às {formatarMinutos(bloco['fim'])}")

def horasParaMinutos(horas, minutos=0):
    return horas*60 + minutos

def formatarMinutos(minutos):
    return f"{minutos//60}h{minutos%60:02d}"

diasSemana = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]
disponibilidade = {
    0: [
        (horasParaMinutos(8, 30), horasParaMinutos(12))
    ],
    1: [
        (horasParaMinutos(8), horasParaMinutos(11)),
        (horasParaMinutos(14), horasParaMinutos(17))
    ],
    2: [
        (horasParaMinutos(8), horasParaMinutos(11))
    ],
    3: [
        (horasParaMinutos(8), horasParaMinutos(11))
    ],
    4: [
        (horasParaMinutos(8), horasParaMinutos(11))
    ],
    5: [
        (horasParaMinutos(8), horasParaMinutos(11))
    ]
}

hoje = datetime.today().date()
horaAtual = datetime.now()
horariosLivres = []

for i in range(14): # gera a lista de horarios livres, com base na disponibilidade
    data = hoje + timedelta(days=i)
    if data.weekday() in disponibilidade:
        for inicio, fim in disponibilidade[data.weekday()]:
            if data == hoje:
                inicio = max(inicio, horaAtual.hour*60+horaAtual.minute)
            if inicio < fim:
                horariosLivres.append(
                    {"data": data, "dia": diasSemana[data.weekday()], "inicio": inicio, "fim": fim}
                )

def imprimirAfazeres(afazeres): # imprime as disponibilidades
    for afazer in afazeres:
        print(afazer)


tarefas = [
    {"nome": "Estruturar o estudo dos projetos pessoais", "duracao": horasParaMinutos(2), "prazo": "24/12/2026"},
    {"nome": "Estruturar o estudo de xadrez", "duracao": horasParaMinutos(2), "prazo": "31/12/2026"},
    {"nome": "Estruturar o estudo a IC", "duracao": horasParaMinutos(1, 30), "prazo": "31/12/2026"}
]

for tarefa in tarefas: # formata o campo do prazo e ordena as datas
    tarefa["prazo"] = datetime.strptime(tarefa["prazo"], "%d/%m/%Y")
tarefas.sort(key=lambda t: t["prazo"])

afazeres = []

for tarefa in tarefas: # calcula os afazeres com base nos horários livres
    encaixou = False
    for bloco in horariosLivres:
        cabeNoTempo = tarefa["duracao"] <= bloco["fim"] - bloco["inicio"]
        antesDoPrazo = bloco["data"] <= tarefa["prazo"].date()
        if cabeNoTempo and antesDoPrazo:
            afazeres.append(f"'{tarefa['nome']}' cabe {bloco['dia']} ({bloco['data'].strftime('%d/%m')}) das {formatarMinutos(bloco['inicio'])} às {formatarMinutos(bloco['inicio']+tarefa['duracao'])}")
            bloco["inicio"] += tarefa["duracao"]
            encaixou = True
            break
    if not encaixou:
        afazeres.append(f"'{tarefa['nome']}' não coube em nenhum dia")


imprimirHorariosLivres(horariosLivres)
imprimirAfazeres(afazeres) 




