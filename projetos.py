from dados import projetos, gerarIdProjeto, adicionarProjetoAosDados
from atividades import getAtividade

def getProjeto(idProjeto):
    for projeto in projetos:
        if projeto["id"] == idProjeto:
            return projeto
    return None

def criarProjeto(nome, descricao, prazo, prioridade = 3):
    # quanto maior o valor, maior a prioridade, para este campo
    projeto = {"id": gerarIdProjeto(), "nome": nome, "descricao": descricao, "prazo": prazo, "prioridade": prioridade, "atividades": [], "duracaoTotal": 0}
    adicionarProjetoAosDados(projeto)
    return projeto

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
        projeto["atividades"].append(atividade)
    else:
        projeto["atividades"].insert(posicao, atividade)
    atividade["projeto"] = idProjeto
    projeto["duracaoTotal"] += atividade["duracao"]
    return True 

def removerAtividadeDoProjeto(idAtividade, idProjeto):
    resultado = validarAssociacaoAtividadeProjeto(idAtividade, idProjeto)
    if resultado is None:
        return False
    atividade, projeto = resultado

    projeto["atividades"].remove(atividade)
    atividade["projeto"] = None
    projeto["duracaoTotal"] -= atividade["duracao"]
    return True


def reordenarAtividadeNaListaDoProjeto(idAtividade, idProjeto, novaPosicao):
    resultado = validarAssociacaoAtividadeProjeto(idAtividade, idProjeto)
    if resultado is None:
        return False
    atividade, projeto = resultado

    if novaPosicao != projeto["atividades"].index(atividade) and (novaPosicao >= 0 and novaPosicao <= len(projeto["atividades"]) - 1):
        posicaoAtual = projeto["atividades"].index(atividade)
        projeto["atividades"].pop(posicaoAtual)
        projeto["atividades"].insert(novaPosicao, atividade)
        return True
    return False


