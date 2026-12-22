from dados import atividades, gerarIdAtividade, adicionarAtividadeAosDados

'''
import json
def salvarAtividades(atividades, caminho="atividades.json"):
    paraSalvar = []
    for atividade in atividades:
        copia = atividade.copy()
        copia["prazo"] = dataParaTexto(copia["prazo"])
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
        atividade["prazo"] = textoParaData(atividade["prazo"])
    return dados
'''

def criarAtividade(nome, descricao, duracao, prazo, prioridade = 3):
    # quanto maior o valor, maior a prioridade, para este campo
    atividade = {"id": gerarIdAtividade(), "nome": nome, "descricao": descricao, "prazo": prazo, "prioridade": prioridade, "projeto": None, "duracao": duracao}
    adicionarAtividadeAosDados(atividade)
    return atividade

def getAtividade(idAtividade):
    for atividade in atividades:
        if atividade["id"] == idAtividade:
            return atividade
    return None

