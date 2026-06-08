from ecoroute_system import FrotaService, Database, VeiculoFactory, MenorDistanciaStrategy

def test_singleton():
    db1 = Database()
    db2 = Database()
    assert db1 is db2
    print("[Teste Singleton] OK: Database é única.")

def test_factory():
    v1 = VeiculoFactory.criar_veiculo("1")
    v2 = VeiculoFactory.criar_veiculo("2")
    assert "Elétrico" in v1.get_tipo()
    assert "Diesel" in v2.get_tipo()
    print("[Teste Factory] OK: Veículos criados corretamente.")

def test_strategy():
    strategy = MenorDistanciaStrategy()
    matriz = [[2, 10, 15], [4, 8, 16], [9, 9, 4]]
    resultado = strategy.calcular(matriz)
    assert resultado == [2, 8, 4]
    print("[Teste Strategy] OK: Cálculo de menor distância validado.")

def test_crud():
    service = FrotaService()
    # Create
    service.cadastrar_linha("99", 15, 10, ["A", "B"], "1")
    linha = service.db.obter_linha("99")
    assert linha is not None
    
    # Update
    service.atualizar_status("99", 20, 5)
    assert service.db.obter_linha("99")["tempo"] == 20
    
    # Delete
    service.remover_linha("99")
    assert service.db.obter_linha("99") is None
    print("[Teste CRUD] OK: Create, Read, Update, Delete funcionando.")

if __name__ == "__main__":
    try:
        test_singleton()
        test_factory()
        test_strategy()
        test_crud()
        print("\n[VALIDAÇÃO FINAL] Todos os requisitos técnicos foram cumpridos com sucesso!")
    except Exception as e:
        print(f"\n[ERRO NA VALIDAÇÃO] {e}")
