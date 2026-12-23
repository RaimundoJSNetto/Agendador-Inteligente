from dados import projetos, gerarIdProjeto, adicionarProjetoAosDados
from atividades import getAtividade

def criarProjeto(nome, descricao, prazo, prioridade = 3):
    # quanto maior o valor, maior a prioridade, para este campo
    projeto = {"id": gerarIdProjeto(), "nome": nome, "descricao": descricao, "prazo": prazo, "prioridade": prioridade, "atividades": []}
    adicionarProjetoAosDados(projeto)
    return projeto

def getProjeto(idProjeto):
    for projeto in projetos:
        if projeto["id"] == idProjeto:
            return projeto
    return None

def obterAtividadeEProjeto(idAtividade, idProjeto):
    atividade = getAtividade(idAtividade)
    projeto = getProjeto(idProjeto)
    if  atividade is None or projeto is None:
        return None
    return (atividade, projeto)

def validarAtividadeDisponivel(idAtividade, idProjeto):
    resultado = obterAtividadeEProjeto(idAtividade, idProjeto)
    if resultado is None:
        return None
    atividade, projeto = resultado
    
    if atividade["projeto"] is None:
        return (atividade, projeto)
    
    return None

def validarAssociacaoAtividadeProjeto(idAtividade, idProjeto):
    resultado = obterAtividadeEProjeto(idAtividade, idProjeto)
    if resultado is None:
        return None
    atividade, projeto = resultado

    if atividade["projeto"] == idProjeto:
        return (atividade, projeto)

    return None

def adicionarAtividadeAoProjeto(idAtividade, idProjeto, posicao = -1):
    resultado = validarAtividadeDisponivel(idAtividade, idProjeto)
    if resultado is None:
        return False
    atividade, projeto = resultado

    if posicao != -1 and not(posicao >= 0 and posicao <= len(projeto["atividades"])):
        return False
    if posicao == -1:
        projeto["atividades"].append(idAtividade)
    else:
        projeto["atividades"].insert(posicao, idAtividade)
    atividade["projeto"] = idProjeto
    return True 

def removerAtividadeDoProjeto(idAtividade, idProjeto):
    resultado = validarAssociacaoAtividadeProjeto(idAtividade, idProjeto)
    if resultado is None:
        return False
    atividade, projeto = resultado

    projeto["atividades"].remove(idAtividade)
    atividade["projeto"] = None
    return True

def reordenarAtividadeNaListaDoProjeto(idAtividade, idProjeto, novaPosicao):
    resultado = validarAssociacaoAtividadeProjeto(idAtividade, idProjeto)
    if resultado is None:
        return False
    projeto = getProjeto(idProjeto)

    posicaoAtual = projeto["atividades"].index(idAtividade)

    if novaPosicao != posicaoAtual and 0 <= novaPosicao < len(projeto["atividades"]):
        projeto["atividades"].pop(posicaoAtual)
        projeto["atividades"].insert(novaPosicao, idAtividade)
        return True
    return False

def duracaoTotalDoProjeto(idProjeto):
    projeto = getProjeto(idProjeto)
    if projeto is None:
        return None

    duracaoTotal = 0
    for idAtividade in projeto["atividades"]:
        atividade = getAtividade(idAtividade)
        duracaoTotal += atividade["duracao"]

    return duracaoTotal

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
        if(len(set(projetosDaAtividade)) > 1):
            atividadesSemDependenciaExclusiva.append((idAtividade, projetosDaAtividade))

    if atividadesSemDependenciaExclusiva:
        inconsistencias.append({"atividadesSemDependenciaExclusiva": atividadesSemDependenciaExclusiva})
        
    return inconsistencias

