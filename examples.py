"""
Exemplos práticos de aplicação do Hill Climbing
"""

import random
import math
from typing import List, Tuple
from hill_climbing import (
    SimpleHillClimbing,
    SteepestAscentHillClimbing,
    StochasticHillClimbing,
    RandomRestartHillClimbing
)


# ==================== EXEMPLO 1: Otimização de Função Matemática ====================

def optimization_example():
    """
    Exemplo 1: Maximizar a função f(x, y) = -(x^2 + y^2) + 10
    (Função com um máximo global em (0, 0))
    """
    print("=" * 70)
    print("EXEMPLO 1: Otimização de Função Matemática")
    print("Objetivo: Maximizar f(x, y) = -(x^2 + y^2) + 10")
    print("=" * 70)
    
    def objective_function(state: Tuple[float, float]) -> float:
        """Função objetivo: -(x^2 + y^2) + 10"""
        x, y = state
        return -(x**2 + y**2) + 10
    
    def get_neighbors(state: Tuple[float, float]) -> List[Tuple[float, float]]:
        """Gera vizinhos variando x e y em pequenos passos"""
        x, y = state
        step = 0.1
        neighbors = []
        
        for dx in [-step, 0, step]:
            for dy in [-step, 0, step]:
                if dx != 0 or dy != 0:
                    neighbors.append((x + dx, y + dy))
        
        return neighbors
    
    # Estado inicial aleatório
    initial_state = (random.uniform(-5, 5), random.uniform(-5, 5))
    print(f"\nEstado inicial: ({initial_state[0]:.2f}, {initial_state[1]:.2f})")
    print(f"Score inicial: {objective_function(initial_state):.4f}\n")
    
    # Steepest-Ascent Hill Climbing
    climber = SteepestAscentHillClimbing(max_iterations=100)
    final_state, final_score = climber.climb(initial_state, objective_function, get_neighbors)
    
    print(f"Estado final: ({final_state[0]:.2f}, {final_state[1]:.2f})")
    print(f"Score final: {final_score:.4f}")
    print(f"Iterações: {len(climber.get_history())}")
    print(f"Máximo teórico em (0, 0): {objective_function((0, 0)):.4f}")
    
    return climber.get_history(), objective_function


# ==================== EXEMPLO 2: Problema das N-Rainhas ====================

def n_queens_example(n: int = 8):
    """
    Exemplo 2: Problema das N-Rainhas
    Objetivo: Posicionar N rainhas em um tabuleiro NxN sem que se ataquem
    """
    print("\n" + "=" * 70)
    print(f"EXEMPLO 2: Problema das {n}-Rainhas")
    print(f"Objetivo: Posicionar {n} rainhas sem ataques")
    print("=" * 70)
    
    def count_attacks(state: List[int]) -> int:
        """Conta o número de pares de rainhas que se atacam"""
        attacks = 0
        n = len(state)
        
        for i in range(n):
            for j in range(i + 1, n):
                # Mesma linha (não possível pela representação)
                # Mesma diagonal
                if abs(state[i] - state[j]) == abs(i - j):
                    attacks += 1
        
        return attacks
    
    def objective_function(state: List[int]) -> float:
        """Maximizar = minimizar ataques (retorna negativo)"""
        return -count_attacks(state)
    
    def get_neighbors(state: List[int]) -> List[List[int]]:
        """Gera vizinhos movendo uma rainha para outra linha"""
        neighbors = []
        n = len(state)
        
        for col in range(n):
            for row in range(n):
                if row != state[col]:
                    neighbor = state.copy()
                    neighbor[col] = row
                    neighbors.append(neighbor)
        
        return neighbors
    
    def generate_initial_state() -> List[int]:
        """Gera um estado inicial aleatório"""
        return [random.randint(0, n - 1) for _ in range(n)]
    
    # Random Restart Hill Climbing (melhor para este problema)
    print("\nUsando Random-Restart Hill Climbing...")
    base_climber = SteepestAscentHillClimbing(max_iterations=100)
    climber = RandomRestartHillClimbing(base_climber, num_restarts=20)
    
    final_state, final_score = climber.climb(
        generate_initial_state,
        objective_function,
        get_neighbors
    )
    
    attacks = -final_score
    print(f"\nEstado final: {final_state}")
    print(f"Número de ataques: {int(attacks)}")
    
    if attacks == 0:
        print("✓ SOLUÇÃO ENCONTRADA! Nenhum ataque.")
    else:
        print(f"✗ Máximo local: {int(attacks)} ataques restantes")
    
    # Visualizar tabuleiro
    print("\nTabuleiro:")
    print_board(final_state)
    
    return final_state, climber.get_all_histories()


def print_board(state: List[int]):
    """Imprime o tabuleiro de xadrez com as rainhas"""
    n = len(state)
    for row in range(n):
        line = ""
        for col in range(n):
            if state[col] == row:
                line += " Q "
            else:
                line += " . "
        print(line)


# ==================== EXEMPLO 3: Problema do Caixeiro Viajante (TSP) ====================

def tsp_example(num_cities: int = 10):
    """
    Exemplo 3: Problema do Caixeiro Viajante (versão simplificada)
    Objetivo: Encontrar a rota mais curta visitando todas as cidades
    """
    print("\n" + "=" * 70)
    print(f"EXEMPLO 3: Caixeiro Viajante ({num_cities} cidades)")
    print("Objetivo: Minimizar distância total da rota")
    print("=" * 70)
    
    # Gerar cidades aleatórias
    cities = [(random.uniform(0, 100), random.uniform(0, 100)) 
              for _ in range(num_cities)]
    
    def distance(city1: Tuple[float, float], city2: Tuple[float, float]) -> float:
        """Calcula distância euclidiana entre duas cidades"""
        return math.sqrt((city1[0] - city2[0])**2 + (city1[1] - city2[1])**2)
    
    def total_distance(route: List[int]) -> float:
        """Calcula distância total da rota"""
        dist = 0
        for i in range(len(route)):
            dist += distance(cities[route[i]], cities[route[(i + 1) % len(route)]])
        return dist
    
    def objective_function(route: List[int]) -> float:
        """Maximizar = minimizar distância (retorna negativo)"""
        return -total_distance(route)
    
    def get_neighbors(route: List[int]) -> List[List[int]]:
        """Gera vizinhos usando 2-opt: inverte segmentos da rota"""
        neighbors = []
        n = len(route)
        
        for i in range(n - 1):
            for j in range(i + 2, n):
                neighbor = route.copy()
                # Inverte o segmento entre i+1 e j
                neighbor[i + 1:j + 1] = reversed(neighbor[i + 1:j + 1])
                neighbors.append(neighbor)
        
        return neighbors
    
    def generate_initial_route() -> List[int]:
        """Gera uma rota inicial aleatória"""
        route = list(range(num_cities))
        random.shuffle(route)
        return route
    
    # Usar Random Restart para melhor resultado
    print("\nUsando Random-Restart Hill Climbing...")
    base_climber = SteepestAscentHillClimbing(max_iterations=100)
    climber = RandomRestartHillClimbing(base_climber, num_restarts=10)
    
    final_route, final_score = climber.climb(
        generate_initial_route,
        objective_function,
        get_neighbors
    )
    
    final_distance = -final_score
    
    print(f"\nRota final: {final_route}")
    print(f"Distância total: {final_distance:.2f}")
    print(f"Número de reinícios: 10")
    
    return cities, final_route, climber.get_all_histories()


# ==================== EXEMPLO 4: Comparação de Variantes ====================

def compare_variants():
    """
    Exemplo 4: Compara diferentes variantes do Hill Climbing
    """
    print("\n" + "=" * 70)
    print("EXEMPLO 4: Comparação de Variantes")
    print("=" * 70)
    
    # Função com múltiplos máximos locais
    def objective_function(x: float) -> float:
        """Função com múltiplos picos"""
        return math.sin(x) * x + math.cos(x * 2) * 5
    
    def get_neighbors(x: float) -> List[float]:
        """Vizinhos com pequeno passo"""
        step = 0.1
        return [x - step, x + step]
    
    initial_state = random.uniform(0, 10)
    
    variants = [
        ("Simple", SimpleHillClimbing(max_iterations=100)),
        ("Steepest-Ascent", SteepestAscentHillClimbing(max_iterations=100)),
        ("Stochastic", StochasticHillClimbing(max_iterations=100))
    ]
    
    print(f"\nEstado inicial: {initial_state:.2f}")
    print(f"Score inicial: {objective_function(initial_state):.4f}\n")
    
    results = []
    for name, climber in variants:
        final_state, final_score = climber.climb(initial_state, objective_function, get_neighbors)
        iterations = len(climber.get_history())
        
        print(f"{name}:")
        print(f"  Estado final: {final_state:.2f}")
        print(f"  Score final: {final_score:.4f}")
        print(f"  Iterações: {iterations}\n")
        
        results.append((name, climber.get_history()))
    
    return results, objective_function


# ==================== Função Principal ====================

def main():
    """Executa todos os exemplos"""
    print("\n" + "=" * 70)
    print(" " * 15 + "HILL CLIMBING - EXEMPLOS PRÁTICOS")
    print(" " * 20 + "Estrutura de Dados")
    print("=" * 70)
    
    # Exemplo 1: Otimização de função
    history1, func1 = optimization_example()
    
    # Exemplo 2: N-Rainhas
    state2, histories2 = n_queens_example(8)
    
    # Exemplo 3: Caixeiro Viajante
    cities3, route3, histories3 = tsp_example(10)
    
    # Exemplo 4: Comparação de variantes
    results4, func4 = compare_variants()
    
    print("\n" + "=" * 70)
    print("Para visualizar os gráficos, execute: python visualizations.py")
    print("=" * 70)
    
    return {
        'optimization': (history1, func1),
        'n_queens': (state2, histories2),
        'tsp': (cities3, route3, histories3),
        'comparison': (results4, func4)
    }


if __name__ == "__main__":
    random.seed(42)  # Para resultados reproduzíveis
    main()
