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

test_verificador_tudo_certo()
test_verificador_atividade_inexistente()
print("ok")


