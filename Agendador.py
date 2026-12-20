from datetime import datetime, timedelta

def horasParaMinutos(horas, minutos=0):
    return horas*60 + minutos

def formatarMinutos(minutos):
    return f"{minutos//60}h{minutos%60:02d}"

def dataParaDado(data):
    return datetime.strptime(data, "%d/%m/%Y")

def formatarDado(dado):
    return dado.strftime('%d/%m/%Y')

def criarHorariosLivres(disponibilidade): # gera a lista de horarios livres, com base na disponibilidade
    diasSemana = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]
    hoje = datetime.today().date()
    horaAtual = datetime.now()
    horariosLivres = []

    for i in range(14): 
        data = hoje + timedelta(days=i)
        if data.weekday() in disponibilidade:
            for inicio, fim in disponibilidade[data.weekday()]:
                if data == hoje:
                    inicio = max(inicio, horaAtual.hour*60+horaAtual.minute)
                if inicio < fim:
                    horariosLivres.append(
                        {"data": data, "dia": diasSemana[data.weekday()], "inicio": inicio, "fim": fim}
                    )
    return horariosLivres

def criarAtividade(id, nome, duracao, prazo, projeto = None, prioridade = 3):
    # quanto maior o valor, maior a prioridade, para este campo
    return {"id": id, "nome": nome, "duracao": duracao, "prazo": prazo, "projeto": projeto, "prioridade": prioridade}

def imprimirHorariosLivres(blocos): # imprime os blocos de horarios livres
    for bloco in blocos:
        print(f"{bloco['dia']}, {formatarDado(bloco['data'])}: das {formatarMinutos(bloco['inicio'])} às {formatarMinutos(bloco['fim'])}")

def imprimirAtividades(alocacoes, naoEncaixados):
    for alocacao in alocacoes:
        print(f"'{alocacao['atividade']['nome']}' cabe {alocacao['dia']} ({formatarDado(alocacao['data'])}) das {formatarMinutos(alocacao['inicio'])} às {formatarMinutos(alocacao['fim'])}")
    for atividade in naoEncaixados:
        print(f"'{atividade['nome']}' não coube em nenhum dia")

def agendar(afazeres, horariosLivres): # cria o planejamento com base nos afazeres e nos horarios livres
    blocos = [bloco.copy() for bloco in horariosLivres]
    alocacoes = []
    naoEncaixados = []
    afazeresOrdenados = sorted(afazeres, key=lambda a: (a["prazo"], -a["prioridade"]))

    for atividade in afazeresOrdenados: 
        encaixou = False
        for bloco in blocos:
            cabeNoTempo = atividade["duracao"] <= bloco["fim"] - bloco["inicio"]
            antesDoPrazo = bloco["data"] <= atividade["prazo"].date()
            if cabeNoTempo and antesDoPrazo:
                alocacoes.append( # cria uma alocacao
                    {"atividade": atividade, "data": bloco["data"], "dia": bloco["dia"], "inicio": bloco["inicio"], "fim": bloco["inicio"] + atividade["duracao"]}
                )
                bloco["inicio"] += atividade["duracao"]
                encaixou = True
                break
        if not encaixou:
            naoEncaixados.append(atividade)
    
    return alocacoes, naoEncaixados


disponibilidade = {
    0: [
        (horasParaMinutos(8), horasParaMinutos(12))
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

horariosLivres = criarHorariosLivres(disponibilidade)

afazeres = [
    criarAtividade(1, "Estruturar o estudo dos projetos pessoais", horasParaMinutos(2), dataParaDado("24/12/2026"), prioridade=1),
    criarAtividade(2, "Estruturar o estudo de xadrez", horasParaMinutos(2), dataParaDado("31/12/2026"), prioridade=2),
    criarAtividade(3, "Estruturar o estudo a IC", horasParaMinutos(2), dataParaDado("31/12/2026"), prioridade=3)
]






#imprimirHorariosLivres(horariosLivres)
alocacoes, naoEncaixados = agendar(afazeres, horariosLivres)
imprimirAtividades(alocacoes, naoEncaixados) 

