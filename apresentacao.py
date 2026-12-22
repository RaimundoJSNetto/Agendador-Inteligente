from tempo import formatarMinutos, dataParaTexto, DIAS_SEMANA
from atividades import getAtividade
from projetos import getProjeto, duracaoTotalDoProjeto
import dados

# ---------- Disponibilidade e blocos ----------

def imprimirDisponibilidade(disponibilidade):
    for dia, intervalos in sorted(disponibilidade.items()):
        for inicio, fim in intervalos:
            print(f"{DIAS_SEMANA[dia]}: das {formatarMinutos(inicio)} às {formatarMinutos(fim)}")

def imprimirBlocos(blocos):
    for bloco in blocos:
        print(f"{bloco['dia']}, {dataParaTexto(bloco['data'])}: das {formatarMinutos(bloco['inicio'])} às {formatarMinutos(bloco['fim'])}")

# ---------- Atividades ----------

def textoAtividade(idAtividade, comOrigem=True):
    atividade = getAtividade(idAtividade)
    if atividade is None:
        return f"[{idAtividade}] (atividade não encontrada)"
    
    texto = (f"[{atividade['id']}] {atividade['nome']} | {formatarMinutos(atividade['duracao'])}"f" | prazo {dataParaTexto(atividade['prazo'])} | prioridade {atividade['prioridade']}")
   
    if comOrigem:
        if atividade["projeto"] is None:
            texto += " | avulsa"
        else:
            projeto = getProjeto(atividade["projeto"])
            texto += f" | projeto: {projeto['nome']}" if projeto else " | projeto: ?"
    return texto

def imprimirAtividade(idAtividade):
    print(textoAtividade(idAtividade))

def imprimirAtividades(idsAtividades):
    if not idsAtividades:
        print("(nenhuma atividade)")
    for idAtividade in idsAtividades:
        imprimirAtividade(idAtividade)

# ---------- Projetos ----------

def textoProjeto(idProjeto):
    projeto = getProjeto(idProjeto)
    if projeto is None:
        return f"Projeto [{idProjeto}] (não encontrado)"
    return (f"Projeto [{projeto['id']}] {projeto['nome']} | prazo {dataParaTexto(projeto['prazo'])}"
            f" | duração total {formatarMinutos(duracaoTotalDoProjeto(idProjeto))}")

def imprimirProjeto(idProjeto):
    print(textoProjeto(idProjeto))
    projeto = getProjeto(idProjeto)
    if projeto is None:
        return
    if not projeto["atividades"]:
        print("  (sem atividades)")
    for posicao, idAtividade in enumerate(projeto["atividades"], start=1):
        print(f"  {posicao}. {textoAtividade(idAtividade, comOrigem=False)}")

# ---------- Visão geral ----------

def imprimirEstado(disponibilidade):
    avulsas = [a["id"] for a in dados.atividades if a["projeto"] is None]
    print("=== Atividades avulsas ===")
    imprimirAtividades(avulsas)
    print("\n=== Projetos ===")
    if not dados.projetos:
        print("(nenhum projeto)")
    for projeto in dados.projetos:
        imprimirProjeto(projeto["id"])
        print()
    print("=== Disponibilidade semanal ===")
    imprimirDisponibilidade(disponibilidade)

# ---------- Plano ----------

def imprimirAgenda(alocacoes, naoEncaixados):
    if not alocacoes:
        print("(nenhuma atividade alocada)")
    dataAtual = None
    for alocacao in sorted(alocacoes, key=lambda a: (a["data"], a["inicio"])):
        if alocacao["data"] != dataAtual:
            dataAtual = alocacao["data"]
            print(f"\n{alocacao['dia']}, {dataParaTexto(dataAtual)}")
        atividade = getAtividade(alocacao["idAtividade"])
        nome = atividade["nome"] if atividade else f"(atividade {alocacao['idAtividade']} não encontrada)"
        print(f"  {formatarMinutos(alocacao['inicio'])}-{formatarMinutos(alocacao['fim'])}  {nome}")
    if naoEncaixados:
        print("\nNão couberam:")
        for idAtividade in naoEncaixados:
            print(f"  {textoAtividade(idAtividade, comOrigem=False)}")