from datetime import datetime, timedelta
import json

def horasParaMinutos(horas, minutos=0):
    return horas*60 + minutos

def formatarMinutos(minutos):
    return f"{minutos//60}h{minutos%60:02d}"

def dataParaDado(data):
    return datetime.strptime(data, "%d/%m/%Y")

def formatarDado(dado):
    return dado.strftime('%d/%m/%Y')

'''
def salvarAtividades(atividades, caminho="atividades.json"):
    paraSalvar = []
    for atividade in atividades:
        copia = atividade.copy()
        copia["prazo"] = formatarDado(copia["prazo"])
        paraSalvar.append(copia)
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(paraSalvar, arquivo, ensure_ascii=False, indent=2)

def carregarAtividades(caminho="atividades.json"):
    try:
        with open(caminho, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
    except FileNotFoundError:
        return []
    for atividade in dados:
        atividade["prazo"] = dataParaDado(atividade["prazo"])
    return dados
'''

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

def imprimirDisponibilidade(disponibilidade):
    diasSemana = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]
    for dia, blocos in disponibilidade.items():
        for inicio, fim in blocos:
            print(f"{diasSemana[dia]}: das {formatarMinutos(inicio)} às {formatarMinutos(fim)}")

def validarBloco(dia, inicio, fim):
    if not(fim > inicio and inicio>=0 and fim <= horasParaMinutos(23, 59)): # verifica se o intervalo de tempo e valido
        print("Intervalo de disponibilidade inválido")
        return False
    if not(dia >= 0 and dia <= 6): # verifica se o dia e valido
        print("Dia inválido")
        return False
    return True

def aumentarDisponibilidade(disponibilidade, dia, inicio, fim):
    if not validarBloco(dia, inicio, fim):
        return
    intervalos = disponibilidade.get(dia, []) + [(inicio, fim)]
    intervalos.sort()
    resultado = []
    for ultimoInicio, ultimoFim in intervalos:
        if resultado and ultimoInicio <= resultado[-1][1]:
            # encosta ou se sobrepõe ao último guardado: funda os dois
            resultado[-1] = (resultado[-1][0], max(resultado[-1][1], ultimoFim))   # o fim é o maior dos dois
        else:
            resultado.append((ultimoInicio, ultimoFim))
    disponibilidade[dia] = resultado

def reduzirDisponibilidade(disponibilidade, dia, inicio, fim):
    if not validarBloco(dia, inicio, fim):
        return
    resultado = []
    for a, b in disponibilidade.get(dia, []):
        fimEsquerda = min(b, inicio)    # ate onde sobra antes do corte
        inicioDireita = max(a, fim)     # a partir de onde sobra depois do corte
        if a < fimEsquerda:   
            resultado.append((a, fimEsquerda))
        if inicioDireita < b:   
            resultado.append((inicioDireita, b))
    if resultado:
        disponibilidade[dia] = resultado
    else:
        disponibilidade.pop(dia, None)   # dia sem horario some do dicionario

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

#alocacoes, naoEncaixados = agendar(afazeres, horariosLivres)
#imprimirAtividades(alocacoes, naoEncaixados) 

print("Disponibilidade Antes:\n")
aumentarDisponibilidade(disponibilidade, 5, horasParaMinutos(14), horasParaMinutos(17))
aumentarDisponibilidade(disponibilidade, 5, horasParaMinutos(18), horasParaMinutos(20))
imprimirDisponibilidade(disponibilidade)
print("\n" + "-"*25)
print("Disponibilidade depois:\n")

#reduzirDisponibilidade(disponibilidade, 5, horasParaMinutos(0), horasParaMinutos(23, 59))
'''
reduzirDisponibilidade(disponibilidade, 5, horasParaMinutos(14), horasParaMinutos(17))
reduzirDisponibilidade(disponibilidade, 5, horasParaMinutos(8), horasParaMinutos(11))
'''
reduzirDisponibilidade(disponibilidade, 5, horasParaMinutos(0), horasParaMinutos(23))
#aumentarDisponibilidade(disponibilidade, 5, horasParaMinutos(8), horasParaMinutos(17))

imprimirDisponibilidade(disponibilidade)


