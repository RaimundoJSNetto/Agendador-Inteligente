from tempo import formatarMinutos, formatarDado, DIAS_SEMANA

def imprimirDisponibilidade(disponibilidade):
    for dia, blocos in sorted(disponibilidade.items()):
        for inicio, fim in blocos:
            print(f"{DIAS_SEMANA[dia]}: das {formatarMinutos(inicio)} às {formatarMinutos(fim)}")

def imprimirHorariosLivres(blocos): # imprime os blocos de horarios livres
    for bloco in blocos:
        print(f"{bloco['dia']}: {formatarDado(bloco['data'])}: das {formatarMinutos(bloco['inicio'])} às {formatarMinutos(bloco['fim'])}")

def imprimirAlocacoes(alocacoes, naoEncaixados):
    for alocacao in alocacoes:
        print(f"'{alocacao['atividade']['nome']}' cabe {alocacao['dia']} ({formatarDado(alocacao['data'])}) das {formatarMinutos(alocacao['inicio'])} às {formatarMinutos(alocacao['fim'])}")
    for atividade in naoEncaixados:
        print(f"'{atividade['nome']}' não coube em nenhum dia")

def imprimirAtividades(atividades):
    for atividade in atividades:
        print(atividade + "\n")