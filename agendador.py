def agendar(atividades, blocos): # atribui as atividades aos blocos de horarios livres
    blocos = [bloco.copy() for bloco in blocos]
    alocacoes = []
    naoEncaixados = []
    atividadesOrdenadas = sorted(atividades, key=lambda a: (a["prazo"], -a["prioridade"]))

    for atividade in atividadesOrdenadas: 
        encaixou = False
        for bloco in blocos:
            cabeNoTempo = atividade["duracao"] <= bloco["fim"] - bloco["inicio"]
            antesDoPrazo = bloco["data"] <= atividade["prazo"]
            if cabeNoTempo and antesDoPrazo:
                alocacoes.append( # cria uma alocacao
                    {"idAtividade": atividade["id"], "data": bloco["data"], "dia": bloco["dia"], "inicio": bloco["inicio"], "fim": bloco["inicio"] + atividade["duracao"]}
                )
                bloco["inicio"] += atividade["duracao"]
                encaixou = True
                break
        if not encaixou:
            naoEncaixados.append(atividade["id"])
    return alocacoes, naoEncaixados

