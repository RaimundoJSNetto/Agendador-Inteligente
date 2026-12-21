from datetime import datetime, timedelta
from tempo import horasParaMinutos, DIAS_SEMANA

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

def criarHorariosLivres(disponibilidade): # gera a lista de horarios livres, com base na disponibilidade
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
                        {"data": data, "dia": DIAS_SEMANA[data.weekday()], "inicio": inicio, "fim": fim}
                    )
    return horariosLivres