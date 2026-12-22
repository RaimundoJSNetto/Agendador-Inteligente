projetos = []
atividades = [
    
]

'''criarAtividade("Estruturar o estudo dos projetos pessoais", horasParaMinutos(2), textoParaData("27/12/2026"), prioridade=1),
criarAtividade("Estruturar o estudo de xadrez", horasParaMinutos(2), textoParaData("31/12/2026"), prioridade=2),
criarAtividade("Estruturar o estudo a IC", horasParaMinutos(2), textoParaData("31/12/2026"), prioridade=3)'''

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