"""
Demonstração interativa do Hill Climbing
Execute este arquivo para uma demonstração passo a passo
"""

from hill_climbing import SteepestAscentHillClimbing
import random


def interactive_demo():
    """Demonstração interativa simples"""
    print("\n" + "="*70)
    print(" "*20 + "HILL CLIMBING - DEMO INTERATIVA")
    print("="*70 + "\n")
    
    # Problema simples: encontrar o máximo de f(x) = -(x-5)² + 25
    print("PROBLEMA: Encontrar o máximo de f(x) = -(x-5)² + 25")
    print("Máximo está em x=5, onde f(5) = 25\n")
    
    def objective_function(x):
        return -(x - 5)**2 + 25
    
    def get_neighbors(x):
        step = 0.5
        return [x - step, x + step]
    
    # Estado inicial
    initial = random.uniform(0, 10)
    print(f"Estado inicial: x = {initial:.2f}")
    print(f"Score inicial: f({initial:.2f}) = {objective_function(initial):.2f}\n")
    
    # Executar Hill Climbing
    climber = SteepestAscentHillClimbing(max_iterations=50)
    final, score = climber.climb(initial, objective_function, get_neighbors)
    
    # Mostrar histórico passo a passo
    print("TRAJETÓRIA DO ALGORITMO:")
    print("-" * 70)
    history = climber.get_history()
    
    for i, (state, score) in enumerate(history):
        print(f"Iteração {i:2d}: x = {state:6.2f} → f(x) = {score:6.2f}")
        
        if i > 0:
            improvement = score - history[i-1][1]
            if improvement > 0:
                print(f"             ↑ Melhoria: +{improvement:.2f}")
    
    print("-" * 70)
    print(f"\nEstado final: x = {final:.2f}")
    print(f"Score final: f({final:.2f}) = {score:.2f}")
    print(f"Máximo teórico: x = 5.00, f(5) = 25.00")
    print(f"Diferença: {abs(25 - score):.2f}")
    
    if abs(final - 5) < 0.1:
        print("\n✓ SUCESSO! Máximo global encontrado!")
    else:
        print("\n! Máximo local encontrado (próximo ao global)")
    
    print("\n" + "="*70 + "\n")


if __name__ == "__main__":
    random.seed(42)
    interactive_demo()
