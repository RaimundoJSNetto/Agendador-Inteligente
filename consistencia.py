def verificarConsistencia(projetos, atividades):
    inconsistencias = []
    atividadesProjetos = {}
    atividadesPorId = {atividade["id"]: atividade for atividade in atividades}
    projetosPorId = {projeto["id"]: projeto for projeto in projetos}

    for projeto in projetos:
        atividadesInexistentes = []
        atividadesNaoReferenciamProjeto = []
        atividadesDuplicadas = []

        for idAtividade in projeto["atividades"]:
            atividade = atividadesPorId.get(idAtividade)
            if atividade is None: # verifica a existencia da atividade
                atividadesInexistentes.append(idAtividade)
                continue
            if atividade["projeto"] != projeto["id"]: # verifica se a atividade aponta para o projeto
                atividadesNaoReferenciamProjeto.append(idAtividade)
            atividadesProjetos.setdefault(idAtividade, []).append(projeto["id"])

        for idAtividade in set(projeto["atividades"]): #verifica as atividades duplicadas na lista de atividades do projeto
            quantidade = projeto["atividades"].count(idAtividade)
            if quantidade > 1:
                atividadesDuplicadas.append((idAtividade, quantidade))

        if atividadesInexistentes or atividadesNaoReferenciamProjeto or atividadesDuplicadas:
            inconsistencias.append({"idProjeto": projeto["id"], "atividadesInexistentes": atividadesInexistentes, "atividadesNaoReferenciamProjeto": atividadesNaoReferenciamProjeto, "atividadesDuplicadas": atividadesDuplicadas})
        
    for atividade in atividades:
        projetosInexistentes = []
        atividadeNaoReferenciadaPeloProjeto = []

        if atividade["projeto"] is not None: # verifica se a atividade e avulsa ou nao
            projeto = projetosPorId.get(atividade["projeto"])
            if projeto is None: # verifica a existencia do projeto
                projetosInexistentes.append(atividade["projeto"])
            elif atividade["id"] not in projeto["atividades"]: # verifica se o projeto aponta para a atividade
                atividadeNaoReferenciadaPeloProjeto.append(projeto["id"])

        if projetosInexistentes or atividadeNaoReferenciadaPeloProjeto:
            inconsistencias.append({"idAtividade": atividade["id"], "projetosInexistentes": projetosInexistentes, "atividadeNaoReferenciadaPeloProjeto": atividadeNaoReferenciadaPeloProjeto})

    atividadesSemDependenciaExclusiva = []
    for idAtividade, projetosDaAtividade in atividadesProjetos.items():
        if(len(sorted(set(projetosDaAtividade))) > 1):
            atividadesSemDependenciaExclusiva.append((idAtividade, projetosDaAtividade))

    if atividadesSemDependenciaExclusiva:
        inconsistencias.append({"atividadesSemDependenciaExclusiva": atividadesSemDependenciaExclusiva})
        
    return inconsistencias

#def encontrarDuplicados(id):