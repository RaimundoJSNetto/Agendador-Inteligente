projetos = []
atividades = []

proximo_id_atividade = 1
proximo_id_projeto = 1

def gerarIdAtividade():
    global proximo_id_atividade
    id = proximo_id_atividade
    proximo_id_atividade += 1
    return id

def gerarIdProjeto():
    global proximo_id_projeto
    id = proximo_id_projeto
    proximo_id_projeto += 1
    return id

def adicionarProjetoAosDados(projeto):
    projetos.append(projeto)

def adicionarAtividadeAosDados(atividade):
    atividades.append(atividade)

def resetarDados():
    global atividades, projetos, proximo_id_atividade, proximo_id_projeto
    atividades.clear()
    projetos.clear()
    proximo_id_atividade = 1
    proximo_id_projeto = 1