from projetos import verificarConsistencia

def test_verificador_tudo_certo():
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
            "atividadesNaoReferenciamProjeto": []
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
            "atividadesNaoReferenciamProjeto": [10]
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
            "atividadesNaoReferenciamProjeto": [10]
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

#def test_verificador_id_repetido_na_lista_do_projeto():



test_verificador_tudo_certo()
test_verificador_atividade_inexistente()
test_verificador_atividade_aponta_para_outro_projeto()
test_verificador_projeto_inexistente()
test_verificador_atividade_em_dois_projetos()
test_verificador_projeto_nao_lista_a_atividade()
#test_verificador_id_repetido_na_lista_do_projeto()
print("ok")


