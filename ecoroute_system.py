import abc

# ==========================================
# CAMADA DE DADOS (Persistence/Repository)
# ==========================================

class Database:
    """
    Padrão SINGLETON: Garante que haja apenas uma instância do 'banco de dados' em memória.
    """
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Database, cls).__new__(cls)
            cls._instance.linhas = {} # {numero_linha: {tempo: int, lotacao: int, paradas: list}}
        return cls._instance

    def salvar_linha(self, numero, dados):
        self.linhas[numero] = dados

    def obter_linha(self, numero):
        return self.linhas.get(numero)

    def listar_linhas(self):
        return self.linhas

    def deletar_linha(self, numero):
        if numero in self.linhas:
            del self.linhas[numero]
            return True
        return False

# ==========================================
# CAMADA DE NEGÓCIO (Domain/Service)
# ==========================================

# --- Padrão STRATEGY para Cálculo de Rotas ---

class RotaStrategy(abc.ABC):
    @abc.abstractmethod
    def calcular(self, rotas_matriz):
        pass

class MenorDistanciaStrategy(RotaStrategy):
    """
    Implementação baseada na Funcionalidade 1 do código original.
    """
    def calcular(self, rotas_matriz):
        if not rotas_matriz: return []
        menores_valores = []
        num_colunas = len(rotas_matriz[0])
        for col in range(num_colunas):
            valores_coluna = sorted([linha[col] for linha in rotas_matriz])
            menor = valores_coluna[1] if valores_coluna[0] == 0 and len(valores_coluna) > 1 else valores_coluna[0]
            menores_valores.append(menor)
        return menores_valores

# --- Padrão FACTORY METHOD para Criação de Veículos ---

class Veiculo(abc.ABC):
    @abc.abstractmethod
    def get_tipo(self):
        pass

class OnibusEletrico(Veiculo):
    def get_tipo(self):
        return "Ônibus Elétrico (Sustentável)"

class OnibusComum(Veiculo):
    def get_tipo(self):
        return "Ônibus Diesel Comum"

class VeiculoFactory:
    @staticmethod
    def criar_veiculo(tipo):
        if tipo == "1":
            return OnibusEletrico()
        return OnibusComum()

# --- Classe de Serviço (Lógica de CRUD) ---

class FrotaService:
    def __init__(self):
        self.db = Database()
        self.rota_calculator = MenorDistanciaStrategy()

    def cadastrar_linha(self, numero, tempo, lotacao, paradas, tipo_veiculo):
        veiculo = VeiculoFactory.criar_veiculo(tipo_veiculo)
        dados = {
            "tempo": tempo,
            "lotacao": lotacao,
            "paradas": paradas,
            "veiculo": veiculo.get_tipo()
        }
        self.db.salvar_linha(numero, dados)
        print(f"\n[Sucesso] Linha {numero} cadastrada com {veiculo.get_tipo()}.")

    def atualizar_status(self, numero, novo_tempo, nova_lotacao):
        linha = self.db.obter_linha(numero)
        if linha:
            linha["tempo"] = novo_tempo
            linha["lotacao"] = nova_lotacao
            print(f"\n[Sucesso] Status da linha {numero} atualizado.")
        else:
            print("\n[Erro] Linha não encontrada.")

    def remover_linha(self, numero):
        if self.db.deletar_linha(numero):
            print(f"\n[Sucesso] Linha {numero} removida.")
        else:
            print("\n[Erro] Linha não encontrada.")

    def exibir_painel(self):
        linhas = self.db.listar_linhas()
        if not linhas:
            print("\nNenhuma linha cadastrada.")
            return
        
        print("\n=== PAINEL DE CONTROLE DE FROTA (ODS 11.2) ===")
        for num, info in linhas.items():
            print(f"Linha: {num} | Veículo: {info['veiculo']}")
            print(f"  -> Tempo estimado: {info['tempo']} min | Lotação: {info['lotacao']} passageiros")
            print(f"  -> Paradas: {', '.join(info['paradas'])}")
        print("==============================================")

# ==========================================
# CAMADA DE INTERFACE (View/Console)
# ==========================================

def menu():
    service = FrotaService()
    
    # Dados iniciais baseados no Colab (Funcionalidade 2)
    service.cadastrar_linha("Linha 1", 10, 20, ["Praça da Radional", "Colégio Militar"], "1")
    service.cadastrar_linha("Linha 4", 5, 32, ["Rio Anil Shopping", "Ponto Final"], "2")

    while True:
        print("\n--- SISTEMA ECOROUTE ---")
        print("1. Cadastrar Linha (Create)")
        print("2. Visualizar Painel (Read)")
        print("3. Atualizar Status (Update)")
        print("4. Remover Linha (Delete)")
        print("5. Calcular Menor Distância (Strategy)")
        print("0. Sair")
        
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            num = input("Número da Linha: ")
            tempo = int(input("Tempo estimado (min): "))
            lotacao = int(input("Lotação atual: "))
            paradas = input("Paradas (separadas por vírgula): ").split(",")
            tipo = input("Tipo de Veículo (1-Elétrico, 2-Comum): ")
            service.cadastrar_linha(num, tempo, lotacao, paradas, tipo)

        elif opcao == "2":
            service.exibir_painel()

        elif opcao == "3":
            num = input("Número da Linha para atualizar: ")
            tempo = int(input("Novo tempo: "))
            lotacao = int(input("Nova lotação: "))
            service.atualizar_status(num, tempo, lotacao)

        elif opcao == "4":
            num = input("Número da Linha para remover: ")
            service.remover_linha(num)

        elif opcao == "5":
            # Exemplo de uso da lógica de matriz do Colab
            matriz_exemplo = [[2, 10, 15], [4, 8, 16], [9, 9, 4]]
            resultado = service.rota_calculator.calcular(matriz_exemplo)
            print(f"\n[Strategy] Menores distâncias calculadas por coluna: {resultado}")

        elif opcao == "0":
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()
