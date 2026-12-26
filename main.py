from tempo import horasParaMinutos, textoParaData
from disponibilidade import criarBlocos, aumentarDisponibilidade, reduzirDisponibilidade
from atividades import criarAtividade
from projetos import criarProjeto, adicionarAtividadeAoProjeto, getProjeto, removerAtividadeDoProjeto, reordenarAtividadeNaListaDoProjeto, duracaoTotalDoProjeto
from agendador import agendar
from apresentacao import imprimirProjeto
from dados import atividades, projetos, resetarDados
from apresentacao import imprimirAtividades, imprimirAgenda
from tempo import textoParaData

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

    criarAtividade("Estruturar o estudo dos projetos pessoais", "desc1",horasParaMinutos(2), textoParaData("27/12/2026"), prioridade=1),
    criarAtividade("Estruturar o estudo de xadrez", "desc2", horasParaMinutos(2), textoParaData("31/12/2026"), prioridade=2),
    criarAtividade("Estruturar o estudo a IC", "desc3", horasParaMinutos(2), textoParaData("31/12/2026"), prioridade=3)
    imprimirAtividades(atividades)

    resetarDados()

    criarAtividade("Estruturar o estudo de xadrez", "desc2", horasParaMinutos(2), textoParaData("31/12/2026"), prioridade=2),
    criarAtividade("Estruturar o estudo a IC", "desc3", horasParaMinutos(2), textoParaData("31/12/2026"), prioridade=3)
    imprimirAtividades(atividades)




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