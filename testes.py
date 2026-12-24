from consistencia import verificarConsistencia
from datetime import date
from agendador import agendar

def blocoTeste(data, dia, inicio, fim):
    return {"data": data, "dia": dia, "inicio": inicio, "fim": fim}

def atividadeTeste(id, duracao, prazo, prioridade=3, nome=None, descricao="", projeto=None):
    return {"id": id, "nome": nome, "descricao": descricao, "prazo": prazo, "prioridade": prioridade, "projeto": projeto, "duracao": duracao}

def test_agendar_atividade_cabe_no_primeiro_bloco():
    blocos = [blocoTeste(date(2027, 1, 4), "Segunda", 480, 660)]
    atividades = [atividadeTeste(1, 120, date(2027, 1, 10))]

    alocacoes, naoEncaixados = agendar(atividades, blocos)

    esperado = [{"idAtividade": 1, "data": date(2027, 1, 4), "dia": "Segunda",
                 "inicio": 480, "fim": 600}]
    assert alocacoes == esperado, f"Esperava {esperado}, mas recebi: {alocacoes}"
    assert naoEncaixados == []

def test_agendar_vai_para_o_segundo_bloco_quando_nao_cabe_no_primeiro():
    blocos = [
        blocoTeste(date(2027, 1, 4), "Segunda", 480, 540),   # só 1h
        blocoTeste(date(2027, 1, 5), "Terça", 480, 660),     # 3h
    ]
    atividades = [atividadeTeste(1, 120, date(2027, 1, 10))]

    alocacoes, naoEncaixados = agendar(atividades, blocos)

    esperado = [{"idAtividade": 1, "data": date(2027, 1, 5), "dia": "Terça",
                 "inicio": 480, "fim": 600}]
    assert alocacoes == esperado, f"Esperava {esperado}, mas recebi: {alocacoes}"
    assert naoEncaixados == [], f"Esperava nenhuma não encaixada, mas recebi: {naoEncaixados}"


def test_agendar_prazo_antes_de_qualquer_bloco():
    blocos = [blocoTeste(date(2027, 1, 4), "Segunda", 480, 660)]
    atividades = [atividadeTeste(1, 120, date(2027, 1, 3))]   # prazo no domingo

    alocacoes, naoEncaixados = agendar(atividades, blocos)

    assert alocacoes == [], f"Esperava nenhuma alocação, mas recebi: {alocacoes}"
    assert naoEncaixados == [1], f"Esperava [1], mas recebi: {naoEncaixados}"


def test_agendar_bloco_depois_do_prazo_nao_e_usado():
    blocos = [
        blocoTeste(date(2027, 1, 4), "Segunda", 480, 540),   # antes do prazo, mas curto demais
        blocoTeste(date(2027, 1, 6), "Quarta", 480, 660),    # cabe, mas depois do prazo
    ]
    atividades = [atividadeTeste(1, 120, date(2027, 1, 5))]

    alocacoes, naoEncaixados = agendar(atividades, blocos)

    assert alocacoes == [], f"Esperava nenhuma alocação, mas recebi: {alocacoes}"
    assert naoEncaixados == [1], f"Esperava [1], mas recebi: {naoEncaixados}"


def test_agendar_prazo_no_proprio_dia_do_bloco_e_aceito():
    blocos = [blocoTeste(date(2027, 1, 4), "Segunda", 480, 660)]
    atividades = [atividadeTeste(1, 120, date(2027, 1, 4))]   # prazo = dia do bloco

    alocacoes, naoEncaixados = agendar(atividades, blocos)

    esperado = [{"idAtividade": 1, "data": date(2027, 1, 4), "dia": "Segunda",
                 "inicio": 480, "fim": 600}]
    assert alocacoes == esperado, f"Esperava {esperado}, mas recebi: {alocacoes}"
    assert naoEncaixados == []


def test_agendar_duas_atividades_no_mesmo_bloco_uma_depois_da_outra():
    blocos = [blocoTeste(date(2027, 1, 4), "Segunda", 480, 720)]   # 4h
    atividades = [
        atividadeTeste(1, 120, date(2027, 1, 10)),
        atividadeTeste(2, 90, date(2027, 1, 10)),
    ]

    alocacoes, naoEncaixados = agendar(atividades, blocos)

    esperado = [
        {"idAtividade": 1, "data": date(2027, 1, 4), "dia": "Segunda", "inicio": 480, "fim": 600},
        {"idAtividade": 2, "data": date(2027, 1, 4), "dia": "Segunda", "inicio": 600, "fim": 690},
    ]
    assert alocacoes == esperado, f"Esperava {esperado}, mas recebi: {alocacoes}"
    assert naoEncaixados == []


def test_agendar_prioridade_desempata_prazos_iguais():
    blocos = [
        blocoTeste(date(2027, 1, 4), "Segunda", 480, 660),   # 3h: só cabe uma de 2h
        blocoTeste(date(2027, 1, 5), "Terça", 480, 660),
    ]
    atividades = [
        atividadeTeste(1, 120, date(2027, 1, 10), prioridade=2),
        atividadeTeste(2, 120, date(2027, 1, 10), prioridade=5),
    ]

    alocacoes, naoEncaixados = agendar(atividades, blocos)

    esperado = [
        {"idAtividade": 2, "data": date(2027, 1, 4), "dia": "Segunda", "inicio": 480, "fim": 600},
        {"idAtividade": 1, "data": date(2027, 1, 5), "dia": "Terça", "inicio": 480, "fim": 600},
    ]
    assert alocacoes == esperado, f"Esperava {esperado}, mas recebi: {alocacoes}"
    assert naoEncaixados == []


def test_agendar_prazo_mais_cedo_vence_prioridade_maior():
    blocos = [
        blocoTeste(date(2027, 1, 4), "Segunda", 480, 660),
        blocoTeste(date(2027, 1, 5), "Terça", 480, 660),
    ]
    atividades = [
        atividadeTeste(1, 120, date(2027, 1, 6), prioridade=1),    # prazo mais cedo, prioridade baixa
        atividadeTeste(2, 120, date(2027, 1, 10), prioridade=5),   # prazo mais tarde, prioridade alta
    ]

    alocacoes, naoEncaixados = agendar(atividades, blocos)

    esperado = [
        {"idAtividade": 1, "data": date(2027, 1, 4), "dia": "Segunda", "inicio": 480, "fim": 600},
        {"idAtividade": 2, "data": date(2027, 1, 5), "dia": "Terça", "inicio": 480, "fim": 600},
    ]
    assert alocacoes == esperado, f"Esperava {esperado}, mas recebi: {alocacoes}"
    assert naoEncaixados == []


def test_agendar_limite_exato_de_tempo():
    blocos = [blocoTeste(date(2027, 1, 4), "Segunda", 480, 660)]   # 180 min

    alocacoes, naoEncaixados = agendar([atividadeTeste(1, 180, date(2027, 1, 10))], blocos)
    assert len(alocacoes) == 1, f"180 em 180 deveria caber, mas recebi: {alocacoes}"
    assert alocacoes[0]["fim"] == 660
    assert naoEncaixados == []

    alocacoes, naoEncaixados = agendar([atividadeTeste(1, 181, date(2027, 1, 10))], blocos)
    assert alocacoes == [], f"181 em 180 não deveria caber, mas recebi: {alocacoes}"
    assert naoEncaixados == [1]


def test_agendar_so_uma_das_atividades_cabe():
    blocos = [blocoTeste(date(2027, 1, 4), "Segunda", 480, 660)]   # 3h
    atividades = [
        atividadeTeste(1, 120, date(2027, 1, 10)),
        atividadeTeste(2, 120, date(2027, 1, 10)),   # sobra só 1h: não cabe
    ]

    alocacoes, naoEncaixados = agendar(atividades, blocos)

    assert [a["idAtividade"] for a in alocacoes] == [1], f"Recebi: {alocacoes}"
    assert naoEncaixados == [2], f"Esperava [2], mas recebi: {naoEncaixados}"


def test_agendar_sem_blocos_ou_sem_atividades():
    alocacoes, naoEncaixados = agendar([atividadeTeste(1, 60, date(2027, 1, 10))], [])
    assert alocacoes == []
    assert naoEncaixados == [1]

    alocacoes, naoEncaixados = agendar([], [blocoTeste(date(2027, 1, 4), "Segunda", 480, 660)])
    assert alocacoes == []
    assert naoEncaixados == []


def test_agendar_nao_altera_os_dados_que_recebe():
    blocos = [
        blocoTeste(date(2027, 1, 4), "Segunda", 480, 720),
        blocoTeste(date(2027, 1, 5), "Terça", 480, 720),
    ]
    atividades = [
        atividadeTeste(1, 120, date(2027, 1, 10)),   # propositalmente fora da ordem de prazo
        atividadeTeste(2, 90, date(2027, 1, 6)),
    ]
    blocosAntes = [b.copy() for b in blocos]
    idsAntes = [a["id"] for a in atividades]

    primeiro = agendar(atividades, blocos)
    segundo = agendar(atividades, blocos)

    assert blocos == blocosAntes, "O agendar alterou a lista de blocos que recebeu"
    assert [a["id"] for a in atividades] == idsAntes, "O agendar reordenou a lista de atividades"
    assert primeiro == segundo, f"Duas chamadas deram resultados diferentes: {primeiro} e {segundo}"
    
def test_verificador_tudo_certo(): # os testes de verificadores sao de verificacao de consistencia
    projetosTeste = [
        {"id": 1, "atividades": [10, 11]},
        {"id": 2, "atividades": [20]}
    ]
    atividadesTeste = [
        {"id": 10, "projeto": 1},
        {"id": 11, "projeto": 1},
        {"id": 20, "projeto": 2},
        {"id": 30, "projeto": None}
    ]

    resultado = verificarConsistencia(projetosTeste, atividadesTeste)

    esperado = []
    assert resultado == esperado, f"Esperava {esperado}, mas recebi: {resultado}"

def test_verificador_atividade_inexistente():
    projetosTeste = [
        {"id": 1, "atividades": [10, 999]}
    ]

    atividadesTeste = [
        {"id": 10, "projeto": 1}
    ]

    resultado = verificarConsistencia(projetosTeste, atividadesTeste)

    esperado = [
        {
            "idProjeto": 1,
            "atividadesInexistentes": [999],
            "atividadesNaoReferenciamProjeto": [],
            "atividadesDuplicadas": []
        }
    ]

    assert resultado == esperado, f"Esperava {esperado}, mas recebi: {resultado}"

def test_verificador_atividade_aponta_para_outro_projeto():
    projetosTeste = [
        {"id": 1, "atividades": [10]},
        {"id": 2, "atividades": []}
    ]

    atividadesTeste = [
        {"id": 10, "projeto": 2}
    ]

    resultado = verificarConsistencia(projetosTeste, atividadesTeste)

    esperado = [
        {
            "idProjeto": 1,
            "atividadesInexistentes": [],
            "atividadesNaoReferenciamProjeto": [10],
            "atividadesDuplicadas": []
        },
        {
            "idAtividade": 10,
            "projetosInexistentes": [],
            "atividadeNaoReferenciadaPeloProjeto": [2]
        }
    ]

    assert resultado == esperado, f"Esperava {esperado}, mas recebi: {resultado}"


def test_verificador_projeto_inexistente():
    projetosTeste = []

    atividadesTeste = [
        {"id": 10, "projeto": 999}
    ]

    resultado = verificarConsistencia(projetosTeste, atividadesTeste)

    esperado = [
        {
            "idAtividade": 10,
            "projetosInexistentes": [999],
            "atividadeNaoReferenciadaPeloProjeto": []
        }
    ]

    assert resultado == esperado, f"Esperava {esperado}, mas recebi: {resultado}"

def test_verificador_atividade_em_dois_projetos():
    projetosTeste = [
        {"id": 1, "atividades": [10]},
        {"id": 2, "atividades": [10]}
    ]

    atividadesTeste = [
        {"id": 10, "projeto": 1}
    ]

    resultado = verificarConsistencia(projetosTeste, atividadesTeste)

    esperado = [
        {
            "idProjeto": 2,
            "atividadesInexistentes": [],
            "atividadesNaoReferenciamProjeto": [10],
            "atividadesDuplicadas": []
        },
        {
            "atividadesSemDependenciaExclusiva": [
                (10, [1, 2])
            ]
        }
    ]

    assert resultado == esperado, f"Esperava {esperado}, mas recebi: {resultado}"

def test_verificador_projeto_nao_lista_a_atividade():
    projetosTeste = [
        {"id": 1, "atividades": []}
    ]

    atividadesTeste = [
        {"id": 10, "projeto": 1}
    ]

    resultado = verificarConsistencia(projetosTeste, atividadesTeste)

    esperado = [
        {
            "idAtividade": 10,
            "projetosInexistentes": [],
            "atividadeNaoReferenciadaPeloProjeto": [1]
        }
    ]

    assert resultado == esperado, f"Esperava {esperado}, mas recebi: {resultado}"

def test_verificador_id_repetido_na_lista_de_atividades_do_projeto():
    projetosTeste = [
        {"id": 1, "atividades": [10, 10, 20, 30, 30, 30]},
    ]

    atividadesTeste = [
        {"id": 10, "projeto": 1},
        {"id": 20, "projeto": 1},
        {"id": 30, "projeto": 1}
    ]

    resultado = verificarConsistencia(projetosTeste, atividadesTeste)

    esperado = [
        {
            "idProjeto": 1,
            "atividadesInexistentes": [],
            "atividadesNaoReferenciamProjeto": [],
            "atividadesDuplicadas": [(10, 2), (30, 3)]
        }
    ]

    assert resultado == esperado, f"Esperava {esperado}, mas recebi: {resultado}"

def rodarTodos():
    testes = [(nome, f) for nome, f in list(globals().items())
              if nome.startswith("test_") and callable(f)]
    falhas = 0
    for nome, funcao in testes:
        try:
            funcao()
            print(f"ok      {nome}")
        except Exception as erro:
            falhas += 1
            print(f"FALHOU  {nome}: {erro}")
    print(f"\n{len(testes) - falhas} de {len(testes)} testes passaram")

if __name__ == "__main__":
    rodarTodos()


