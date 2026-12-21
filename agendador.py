def agendar(atividades, horariosLivres): # atribui as atividades ados blocos de horarios livres
    blocos = [bloco.copy() for bloco in horariosLivres]
    alocacoes = []
    naoEncaixados = []
    atividadesOrdenadas = sorted(atividades, key=lambda a: (a["prazo"], -a["prioridade"]))

    for atividade in atividadesOrdenadas: 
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

def planejar(atividades, disponibilidade): # calcula os blocos livres dos proximos 14 dias e planeja a realizacao das atividades
    horariosLivres = criarHorariosLivres(disponibilidade) # gera os blocos livres dos proximos 14 dias
    return agendar(atividades, horariosLivres)

