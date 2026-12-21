'''
import json
def salvarAtividades(atividades, caminho="atividades.json"):
    paraSalvar = []
    for atividade in atividades:
        copia = atividade.copy()
        copia["prazo"] = formatarDado(copia["prazo"])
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
        atividade["prazo"] = dataParaDado(atividade["prazo"])
    return dados
'''

def criarAtividade(id, nome, duracao, prazo, projeto = None, prioridade = 3):
    # quanto maior o valor, maior a prioridade, para este campo
    return {"id": id, "nome": nome, "duracao": duracao, "prazo": prazo, "projeto": projeto, "prioridade": prioridade}