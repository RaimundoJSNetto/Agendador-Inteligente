'''
Escreva uma lista com 3 tarefas inventadas, cada uma com nome, duração em horas e prazo.
    1) Estruturar o estudo dos projetos pessoais, 2h, 24/12/2026
    2) Estruturar o estudo de Xadrez, 2h, 31/12/2026
    3) Estruturar o estudo para a IC, 2h, 31/12/2026

Escreva outra lista com seus horários livres da semana, por exemplo "segunda, 14h–17h".
    segunda a sábado, 8h-11h


Faça o programa imprimir tudo na tela de forma legível.

'''

from datetime import datetime

tarefas = [
    {"nome": "Estruturar o estudo dos projetos pessoais", "duracao": 2, "prazo": "24/12/2026"},
    {"nome": "Estruturar o estudo de xadrez", "duracao": 2, "prazo": "31/12/2026"},
    {"nome": "Estruturar o estudo a IC", "duracao": 1,"prazo": "31/12/2026"}
]

for tarefa in tarefas:
    tarefa["prazo"] = datetime.strptime(tarefa["prazo"], "%d/%m/%Y")   # transforma texto em data

tarefas.sort(key=lambda t: t["prazo"]) # ordena as tarefas pelo prazo

horariosLivres = [
    {"dia": "Segunda", "inicio": 8, "fim": 11},
    {"dia": "Terça", "inicio": 8, "fim": 11},
    {"dia": "Quarta", "inicio": 8, "fim": 11},
    {"dia": "Quinta", "inicio": 8, "fim": 11},
    {"dia": "Sexta", "inicio": 8, "fim": 11},
    {"dia": "Sábado", "inicio": 8, "fim": 11}
]

for tarefa in tarefas:
    encaixou = False
    for bloco in horariosLivres:
        if tarefa["duracao"] <= bloco["fim"] - bloco["inicio"]:
            print(f"'{tarefa['nome']}' cabe na {bloco['dia']} das {bloco['inicio']}h às {bloco['inicio']+tarefa['duracao']}h")
            bloco["inicio"] += tarefa["duracao"]
            encaixou = True
            break
    if not encaixou:
        print(f"'{tarefa['nome']}' não coube em nenhum dia")

    
        
    




