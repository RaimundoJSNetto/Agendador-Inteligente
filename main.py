from tempo import horasParaMinutos, dataParaDado
from disponibilidade import criarHorariosLivres, aumentarDisponibilidade, reduzirDisponibilidade
from atividades import criarAtividade
from projetos import criarProjeto, adicionarAtividadeAoProjeto, getProjeto, removerAtividadeDoProjeto, reordenarAtividadeNaListaDoProjeto
from agendador import agendar
from apresentacao import imprimirAlocacoes, imprimirDisponibilidade, imprimirHorariosLivres
from dados import atividades, projetos
from apresentacao import imprimirAtividades

def main():
    disponibilidade = {
        0: [
            (horasParaMinutos(8), horasParaMinutos(11))
        ],
        1: [
            (horasParaMinutos(8), horasParaMinutos(11))
        ],
        2: [
            (horasParaMinutos(8), horasParaMinutos(11))
        ],
        3: [
            (horasParaMinutos(8), horasParaMinutos(11))
        ],
        4: [
            (horasParaMinutos(8), horasParaMinutos(11))
        ],
        5: [
            (horasParaMinutos(8), horasParaMinutos(11))
        ]
    }

    projeto = criarProjeto("Projeto duração", "Teste", "10/01/2027")
    
    a1 = criarAtividade("A", "Teste A", 2, "05/01/2027")
    a2 = criarAtividade("B", "Teste B", 3, "06/01/2027")

    adicionarAtividadeAoProjeto(a1["id"], projeto["id"])
    adicionarAtividadeAoProjeto(a2["id"], projeto["id"])

    print(projeto["duracaoTotal"])

    removerAtividadeDoProjeto(a1["id"], projeto["id"])

    print(projeto["duracaoTotal"])


    '''horariosLivres = criarHorariosLivres(disponibilidade)
    alocacoes, naoEncaixados = agendar(atividades, horariosLivres)
    imprimirAlocacoes(alocacoes, naoEncaixados)'''

if __name__ == "__main__":
    main()



'''print("Disponibilidade Inicial:\n")
imprimirDisponibilidade(disponibilidade)
temp = disponibilidade.copy() # salva a disponibilidade inicial

print("\n" + "-"*25)

print("Disponibilidade 1):\n")
aumentarDisponibilidade(disponibilidade, 5, horasParaMinutos(14), horasParaMinutos(17))
imprimirDisponibilidade(disponibilidade)

print("\n" + "-"*25)

print("Disponibilidade 2):\n")
aumentarDisponibilidade(disponibilidade, 5, horasParaMinutos(18), horasParaMinutos(20))
imprimirDisponibilidade(disponibilidade)
temp2 = disponibilidade.copy()

print("\n" + "-"*25)

print("Disponibilidade 3):\n")
aumentarDisponibilidade(disponibilidade, 5, horasParaMinutos(10), horasParaMinutos(15))
imprimirDisponibilidade(disponibilidade)

print("\n" + "-"*25)

print("Disponibilidade 4):\n")
aumentarDisponibilidade(disponibilidade, 5, horasParaMinutos(17), horasParaMinutos(18))
imprimirDisponibilidade(disponibilidade)
disponibilidade = temp.copy() # reseta para a disponibilidade original

print("\n" + "-"*25)

print("Disponibilidade 5):\n")
reduzirDisponibilidade(disponibilidade, 5, horasParaMinutos(9), horasParaMinutos(10))
imprimirDisponibilidade(disponibilidade)
disponibilidade = temp2.copy() # reseta para a disponibilidade do caso 2

print("\n" + "-"*25)

print("Disponibilidade 6):\n")
reduzirDisponibilidade(disponibilidade, 5, horasParaMinutos(14), horasParaMinutos(20))
imprimirDisponibilidade(disponibilidade)
disponibilidade = temp.copy() # reseta para a disponibilidade original

print("\n" + "-"*25)

print("Disponibilidade 7):\n")
reduzirDisponibilidade(disponibilidade, 5, horasParaMinutos(0), horasParaMinutos(23, 59))
imprimirDisponibilidade(disponibilidade)
disponibilidade = temp.copy() # reseta para a disponibilidade original

print("\n" + "-"*25)

print("Disponibilidade 8):\n")
aumentarDisponibilidade(disponibilidade, 6, horasParaMinutos(8), horasParaMinutos(11))
imprimirDisponibilidade(disponibilidade)
disponibilidade = temp.copy() # reseta para a disponibilidade original

print("\n" + "-"*25)

print("Disponibilidade 9):\n")
reduzirDisponibilidade(disponibilidade, 6, horasParaMinutos(0), horasParaMinutos(23, 59))
imprimirDisponibilidade(disponibilidade)
disponibilidade = temp.copy() # reseta para a disponibilidade original'''