"""
Visualizações gráficas para os exemplos de Hill Climbing
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle
import math
from examples import optimization_example, n_queens_example, tsp_example, compare_variants


def plot_optimization_2d():
    """Visualiza a otimização da função 2D"""
    print("Gerando visualização: Otimização de Função 2D...")
    
    history, objective_function = optimization_example()
    
    # Criar figura com subplots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Plot 1: Superfície da função com caminho
    x = np.linspace(-5, 5, 100)
    y = np.linspace(-5, 5, 100)
    X, Y = np.meshgrid(x, y)
    Z = -(X**2 + Y**2) + 10
    
    contour = ax1.contour(X, Y, Z, levels=20, cmap='viridis', alpha=0.6)
    ax1.clabel(contour, inline=True, fontsize=8)
    
    # Plotar caminho do hill climbing
    path_x = [state[0] for state, _ in history]
    path_y = [state[1] for state, _ in history]
    
    ax1.plot(path_x, path_y, 'r-o', linewidth=2, markersize=4, label='Caminho')
    ax1.plot(path_x[0], path_y[0], 'go', markersize=12, label='Início')
    ax1.plot(path_x[-1], path_y[-1], 'r*', markersize=15, label='Final')
    ax1.plot(0, 0, 'b*', markersize=15, label='Ótimo Global')
    
    ax1.set_xlabel('X')
    ax1.set_ylabel('Y')
    ax1.set_title('Trajetória do Hill Climbing')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Plot 2: Convergência
    iterations = list(range(len(history)))
    scores = [score for _, score in history]
    
    ax2.plot(iterations, scores, 'b-o', linewidth=2, markersize=4)
    ax2.axhline(y=10, color='r', linestyle='--', label='Ótimo Global (10)')
    ax2.set_xlabel('Iteração')
    ax2.set_ylabel('Score')
    ax2.set_title('Convergência do Algoritmo')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('/home/ranie/Documents/Ed/optimization_2d.png', dpi=300, bbox_inches='tight')
    print("✓ Salvo: optimization_2d.png\n")
    plt.close()


def plot_n_queens():
    """Visualiza o problema das N-Rainhas"""
    print("Gerando visualização: N-Rainhas...")
    
    state, histories = n_queens_example(8)
    n = len(state)
    
    # Criar figura
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Plot 1: Tabuleiro
    board = np.zeros((n, n))
    
    for col in range(n):
        row = state[col]
        board[row, col] = 1
    
    # Cores do tabuleiro
    colors = np.zeros((n, n, 3))
    for i in range(n):
        for j in range(n):
            if (i + j) % 2 == 0:
                colors[i, j] = [0.9, 0.9, 0.9]  # Branco
            else:
                colors[i, j] = [0.3, 0.3, 0.3]  # Cinza
    
    ax1.imshow(colors, interpolation='nearest')
    
    # Adicionar rainhas
    for col in range(n):
        row = state[col]
        ax1.text(col, row, '♛', fontsize=30, ha='center', va='center', color='red')
    
    ax1.set_xticks(range(n))
    ax1.set_yticks(range(n))
    ax1.set_xticklabels(range(n))
    ax1.set_yticklabels(range(n))
    ax1.set_title(f'Solução das {n}-Rainhas')
    ax1.grid(False)
    
    # Plot 2: Convergência de múltiplas tentativas
    for i, history in enumerate(histories):
        iterations = list(range(len(history)))
        scores = [-score for _, score in history]  # Negativo para mostrar ataques
        ax2.plot(iterations, scores, alpha=0.5, linewidth=1)
    
    ax2.axhline(y=0, color='g', linestyle='--', linewidth=2, label='Solução (0 ataques)')
    ax2.set_xlabel('Iteração')
    ax2.set_ylabel('Número de Ataques')
    ax2.set_title('Convergência (Random Restart)')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('/home/ranie/Documents/Ed/n_queens.png', dpi=300, bbox_inches='tight')
    print("✓ Salvo: n_queens.png\n")
    plt.close()


def plot_tsp():
    """Visualiza o Problema do Caixeiro Viajante"""
    print("Gerando visualização: Caixeiro Viajante...")
    
    cities, route, histories = tsp_example(15)
    
    # Criar figura
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Plot 1: Mapa das cidades e rota
    # Plotar cidades
    cities_x = [city[0] for city in cities]
    cities_y = [city[1] for city in cities]
    
    ax1.scatter(cities_x, cities_y, c='red', s=100, zorder=5, label='Cidades')
    
    # Plotar rota
    for i in range(len(route)):
        city1 = cities[route[i]]
        city2 = cities[route[(i + 1) % len(route)]]
        ax1.plot([city1[0], city2[0]], [city1[1], city2[1]], 
                'b-', linewidth=1.5, alpha=0.7)
    
    # Marcar início
    start_city = cities[route[0]]
    ax1.scatter([start_city[0]], [start_city[1]], c='green', s=200, 
               marker='*', zorder=10, label='Início')
    
    # Numerar cidades
    for i, (x, y) in enumerate(cities):
        ax1.annotate(str(i), (x, y), fontsize=8, ha='center', va='center')
    
    ax1.set_xlabel('X')
    ax1.set_ylabel('Y')
    ax1.set_title('Rota do Caixeiro Viajante')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Plot 2: Convergência
    for i, history in enumerate(histories):
        iterations = list(range(len(history)))
        distances = [-score for _, score in history]
        ax2.plot(iterations, distances, alpha=0.5, linewidth=1, label=f'Tentativa {i+1}')
    
    ax2.set_xlabel('Iteração')
    ax2.set_ylabel('Distância Total')
    ax2.set_title('Convergência (Random Restart)')
    ax2.grid(True, alpha=0.3)
    ax2.legend(loc='upper right', fontsize=8)
    
    plt.tight_layout()
    plt.savefig('/home/ranie/Documents/Ed/tsp.png', dpi=300, bbox_inches='tight')
    print("✓ Salvo: tsp.png\n")
    plt.close()


def plot_comparison():
    """Compara diferentes variantes do Hill Climbing"""
    print("Gerando visualização: Comparação de Variantes...")
    
    results, objective_function = compare_variants()
    
    # Criar figura
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Plot 1: Função e caminhos
    x = np.linspace(0, 10, 1000)
    y = [objective_function(xi) for xi in x]
    
    ax1.plot(x, y, 'k-', linewidth=2, alpha=0.3, label='Função Objetivo')
    
    colors = ['r', 'b', 'g']
    for (name, history), color in zip(results, colors):
        path_x = [state for state, _ in history]
        path_y = [score for _, score in history]
        
        ax1.plot(path_x, path_y, color=color, marker='o', linestyle='-', linewidth=2, 
                markersize=4, label=name, alpha=0.7)
        ax1.plot(path_x[0], path_y[0], color=color, marker='o', markersize=10)
        ax1.plot(path_x[-1], path_y[-1], color=color, marker='*', markersize=12)
    
    ax1.set_xlabel('X')
    ax1.set_ylabel('f(x)')
    ax1.set_title('Função com Múltiplos Máximos Locais')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Plot 2: Convergência
    for (name, history), color in zip(results, colors):
        iterations = list(range(len(history)))
        scores = [score for _, score in history]
        
        ax2.plot(iterations, scores, color=color, marker='o', linestyle='-', linewidth=2, 
                markersize=4, label=name)
    
    ax2.set_xlabel('Iteração')
    ax2.set_ylabel('Score')
    ax2.set_title('Convergência das Variantes')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('/home/ranie/Documents/Ed/comparison.png', dpi=300, bbox_inches='tight')
    print("✓ Salvo: comparison.png\n")
    plt.close()


def plot_search_space():
    """Visualiza o conceito de espaço de busca e máximos locais"""
    print("Gerando visualização: Conceito de Espaço de Busca...")
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Plot 1: Função simples (um máximo global)
    ax1 = axes[0, 0]
    x = np.linspace(-5, 5, 1000)
    y = -(x**2) + 10
    
    ax1.plot(x, y, 'b-', linewidth=2)
    ax1.plot(0, 10, 'r*', markersize=20, label='Máximo Global')
    ax1.set_title('Função Simples (Ideal)')
    ax1.set_xlabel('Estado')
    ax1.set_ylabel('Fitness')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Plot 2: Função com máximos locais
    ax2 = axes[0, 1]
    x = np.linspace(0, 10, 1000)
    y = np.sin(x) * x + np.cos(x * 2) * 5
    
    ax2.plot(x, y, 'b-', linewidth=2)
    
    # Marcar máximos locais aproximados
    local_maxima = [(1.5, 6), (4.5, 8), (7.5, 10)]
    for px, py in local_maxima:
        ax2.plot(px, py, 'yo', markersize=12, label='Máximo Local')
    
    ax2.plot(7.5, 10, 'r*', markersize=20, label='Máximo Global')
    ax2.set_title('Função com Máximos Locais (Desafiador)')
    ax2.set_xlabel('Estado')
    ax2.set_ylabel('Fitness')
    
    # Remover duplicatas na legenda
    handles, labels = ax2.get_legend_handles_labels()
    by_label = dict(zip(labels, handles))
    ax2.legend(by_label.values(), by_label.keys())
    ax2.grid(True, alpha=0.3)
    
    # Plot 3: Conceito de vizinhança
    ax3 = axes[1, 0]
    
    # Criar um grafo simples representando estados
    states = [(1, 2), (2, 1), (2, 3), (3, 2), (3, 4), (4, 3), (4, 5), (5, 4)]
    fitness = {1: 3, 2: 5, 3: 7, 4: 6, 5: 4}
    
    # Posições para visualização
    pos = {1: (0, 3), 2: (1, 5), 3: (2, 7), 4: (3, 6), 5: (4, 4)}
    
    # Desenhar arestas
    for s1, s2 in states:
        x_coords = [pos[s1][0], pos[s2][0]]
        y_coords = [pos[s1][1], pos[s2][1]]
        ax3.plot(x_coords, y_coords, 'gray', linewidth=2, alpha=0.5)
    
    # Desenhar nós
    for state, (x, y) in pos.items():
        color = 'lightgreen' if state == 3 else 'lightblue'
        circle = Circle((x, y), 0.3, color=color, ec='black', linewidth=2, zorder=10)
        ax3.add_patch(circle)
        ax3.text(x, y, f'{state}\n({fitness[state]})', 
                ha='center', va='center', fontsize=10, fontweight='bold')
    
    ax3.set_xlim(-1, 5)
    ax3.set_ylim(2, 8)
    ax3.set_title('Conceito de Vizinhança\n(Verde = Estado Atual)')
    ax3.set_xlabel('Espaço de Estados')
    ax3.set_ylabel('Fitness')
    ax3.grid(True, alpha=0.3)
    ax3.set_aspect('equal')
    
    # Plot 4: Diagrama de fluxo do algoritmo
    ax4 = axes[1, 1]
    ax4.axis('off')
    
    # Criar diagrama de texto
    flowchart_text = """
    ALGORITMO HILL CLIMBING
    
    1. Inicializar com estado aleatório
       ↓
    2. Avaliar vizinhos do estado atual
       ↓
    3. Existe vizinho melhor?
       ├─ SIM → Mover para vizinho melhor
       │         ↓
       │         Voltar ao passo 2
       │
       └─ NÃO → PARAR
                 (Máximo local encontrado)
    
    ESTRATÉGIAS:
    • Simple: Primeiro vizinho melhor
    • Steepest-Ascent: Melhor de todos
    • Stochastic: Aleatório entre melhores
    • Random-Restart: Múltiplas tentativas
    """
    
    ax4.text(0.5, 0.5, flowchart_text, 
            ha='center', va='center',
            fontsize=11, fontfamily='monospace',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    plt.savefig('/home/ranie/Documents/Ed/concepts.png', dpi=300, bbox_inches='tight')
    print("✓ Salvo: concepts.png\n")
    plt.close()


def main():
    """Gera todas as visualizações"""
    print("\n" + "=" * 70)
    print(" " * 15 + "GERANDO VISUALIZAÇÕES GRÁFICAS")
    print("=" * 70 + "\n")
    
    import random
    random.seed(42)  # Reprodutibilidade
    
    # Gerar todas as visualizações
    plot_search_space()
    plot_optimization_2d()
    plot_n_queens()
    plot_tsp()
    plot_comparison()
    
    print("=" * 70)
    print("✓ Todas as visualizações foram geradas com sucesso!")
    print("=" * 70)
    print("\nArquivos criados:")
    print("  1. concepts.png - Conceitos e espaço de busca")
    print("  2. optimization_2d.png - Otimização de função 2D")
    print("  3. n_queens.png - Problema das N-Rainhas")
    print("  4. tsp.png - Caixeiro Viajante")
    print("  5. comparison.png - Comparação de variantes")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
