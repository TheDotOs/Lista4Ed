# Hill Climbing - Projeto de Estrutura de Dados

### O que é Hill Climbing?

**Hill Climbing** (Subida de Encosta) é um algoritmo de busca local usado em otimização. Ele é uma técnica heurística que busca encontrar o melhor estado em um espaço de busca, movendo-se iterativamente para estados vizinhos que apresentam melhor avaliação.

**Analogia:** Imagine escalar uma montanha em meio à neblina, onde você só consegue ver alguns metros ao redor. O Hill Climbing funciona assim: você sempre escolhe dar um passo na direção que te leva mais alto, até não encontrar nenhuma direção que suba mais.

### Objetivos do Algoritmo

1. **Otimização:** Encontrar o máximo (ou mínimo) de uma função objetivo
2. **Eficiência:** Alcançar boas soluções rapidamente, sem explorar todo o espaço
3. **Simplicidade:** Implementação direta e fácil de entender
4. **Aplicabilidade:** Resolver problemas combinatórios e de otimização numérica

### Funcionamento Básico

```
1. Começar com uma solução inicial (estado)
2. Repetir:
   a. Gerar estados vizinhos do estado atual
   b. Avaliar cada vizinho com a função objetivo
   c. Se existe vizinho melhor que o atual:
      - Mover para esse vizinho
   d. Senão:
      - PARAR (máximo local encontrado)
```

---


### Vantagens

1. **Simplicidade de Implementação**
   - Código curto e fácil de entender
   - Poucos parâmetros para configurar
   - Não requer estruturas de dados complexas

2. **Eficiência Computacional**
   - Baixo uso de memória (mantém apenas o estado atual)
   - Rápido em problemas com boa estrutura local
   - Complexidade O(n×m) onde n=iterações e m=vizinhos

3. **Versatilidade**
   - Aplicável a diversos tipos de problemas:
     - Otimização numérica (funções matemáticas)
     - Problemas combinatórios (N-Rainhas, TSP)
     - Machine Learning (ajuste de hiperparâmetros)
     - Processamento de imagens
     - Roteamento de redes

4. **Base para Algoritmos Avançados**
   - Fundamento para Simulated Annealing
   - Componente de algoritmos genéticos
   - Inspiração para busca tabu

### Variantes que Ampliam as Potencialidades

- **Simple Hill Climbing:** Aceita o primeiro vizinho melhor
- **Steepest-Ascent:** Escolhe o melhor dentre todos os vizinhos
- **Stochastic:** Escolhe aleatoriamente entre vizinhos melhores
- **Random-Restart:** Múltiplas execuções para escapar de máximos locais

---

### Principais Problemas

1. **Máximos Locais**
   - O algoritmo pode ficar preso em soluções sub-ótimas
   - Não garante encontrar o máximo global
   - Depende fortemente do estado inicial

2. **Platôs**
   - Regiões planas onde todos os vizinhos têm o mesmo valor
   - O algoritmo não sabe para onde ir
   - Pode parar prematuramente

3. **Cristas (Ridges)**
   - Máximos que exigem múltiplos passos em direção não-ótima
   - Difícil de navegar com mudanças locais

4. **Falta de Memória**
   - Não lembra estados já visitados
   - Pode ciclar em alguns casos
   - Não aprende com tentativas anteriores

### Quando NÃO Usar Hill Climbing

- Problemas com muitos máximos locais
- Espaços de busca muito complexos e irregulares
- Quando é necessária a garantia de otimalidade
- Problemas que requerem exploração global

### Soluções para as Limitações

| Limitação | Solução |
|-----------|---------|
| Máximos locais | Random-Restart Hill Climbing |
| Platôs | Permitir movimentos laterais por N passos |
| Espaço complexo | Simulated Annealing (aceita movimentos piores) |
| Cristas | Movimentos mais complexos (múltiplos passos) |

---

### Estrutura do Projeto

```
Ed/
├── hill_climbing.py      # Implementação do algoritmo
├── examples.py           # Exemplos práticos
├── visualizations.py     # Visualizações gráficas
├── requirements.txt      # Dependências
└── README.md            # Esta documentação
```

### Instalação

```bash
# 1. Criar ambiente virtual (recomendado)
python -m venv venv

# 2. Ativar ambiente virtual
# No Linux/Mac:
source venv/bin/activate
# No Windows:
# venv\Scripts\activate

# 3. Instalar dependências
pip install -r requirements.txt
```

> **Nota:** O ambiente virtual isola as dependências do projeto, evitando conflitos com outros projetos Python.

### Exemplo 1: Otimização de Função Matemática

```python
from hill_climbing import SteepestAscentHillClimbing

# Função objetivo: maximizar f(x,y) = -(x² + y²) + 10
def objective_function(state):
    x, y = state
    return -(x**2 + y**2) + 10

# Gerar vizinhos
def get_neighbors(state):
    x, y = state
    step = 0.1
    neighbors = []
    for dx in [-step, 0, step]:
        for dy in [-step, 0, step]:
            if dx != 0 or dy != 0:
                neighbors.append((x + dx, y + dy))
    return neighbors

# Executar
climber = SteepestAscentHillClimbing(max_iterations=100)
initial = (3.5, 2.7)
final, score = climber.climb(initial, objective_function, get_neighbors)

print(f"Inicial: {initial} → Score: {objective_function(initial):.2f}")
print(f"Final: {final} → Score: {score:.2f}")
```

### Exemplo 2: Problema das N-Rainhas

```python
# Posicionar 8 rainhas sem ataques em tabuleiro 8×8
python examples.py
```

**Saída esperada:**
```
✓ SOLUÇÃO ENCONTRADA! Nenhum ataque.

Tabuleiro:
 Q  .  .  .  .  .  .  . 
 .  .  .  .  Q  .  .  . 
 .  .  .  .  .  .  .  Q 
 .  .  .  .  .  Q  .  . 
 .  .  Q  .  .  .  .  . 
 .  .  .  .  .  .  Q  . 
 .  Q  .  .  .  .  .  . 
 .  .  .  Q  .  .  .  .
```

### Exemplo 3: Caixeiro Viajante (TSP)

Encontra rota mais curta visitando 10 cidades.

### Executar Todos os Exemplos

```bash
# Exemplos com saída no terminal
python examples.py

# Gerar visualizações gráficas
python visualizations.py
```

---

## 📊 Visualizações Gráficas (1,0)

### Visualizações Geradas

O script `visualizations.py` gera 5 imagens PNG:

1. **concepts.png** - Conceitos fundamentais do algoritmo
   - Função simples vs. função com máximos locais
   - Conceito de vizinhança
   - Diagrama de fluxo do algoritmo

2. **optimization_2d.png** - Otimização de função 2D
   - Contorno da função objetivo
   - Trajetória do algoritmo
   - Convergência ao longo das iterações

3. **n_queens.png** - Problema das N-Rainhas
   - Tabuleiro com solução encontrada
   - Convergência de múltiplas tentativas (Random-Restart)

4. **tsp.png** - Caixeiro Viajante
   - Mapa com cidades e rota otimizada
   - Redução da distância ao longo das iterações

5. **comparison.png** - Comparação de variantes
   - Comportamento de Simple, Steepest-Ascent e Stochastic
   - Convergência de cada variante

### Gerando as Visualizações

```bash
python visualizations.py
```

As imagens serão salvas na pasta `Ed/`.

---

## 🎯 Complexidade

### Temporal

- **Por iteração:** O(m) onde m = número de vizinhos
- **Total:** O(n×m) onde n = número de iterações
- **Steepest-Ascent:** Sempre avalia todos os vizinhos
- **Simple:** Pode parar antes de avaliar todos

### Espacial

- **O(1)** - Apenas o estado atual é mantido na memória
- Histórico (opcional): O(n) se guardar todos os estados visitados

---

## 🔧 Implementações Incluídas

### Classes Principais

1. **SimpleHillClimbing**
   - Aceita primeiro vizinho melhor
   - Mais rápido, mas pode ser menos preciso

2. **SteepestAscentHillClimbing**
   - Avalia todos os vizinhos
   - Escolhe o melhor
   - Mais lento, mas melhor qualidade

3. **StochasticHillClimbing**
   - Escolhe aleatoriamente entre vizinhos melhores
   - Adiciona aleatoriedade útil

4. **RandomRestartHillClimbing**
   - Executa múltiplas vezes com estados iniciais diferentes
   - Melhor chance de encontrar máximo global

---

## 📖 Referências

- Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach* (4th ed.)
- Cormen, T. H., et al. (2009). *Introduction to Algorithms* (3rd ed.)
- Goodrich, M. T., & Tamassia, R. (2013). *Data Structures and Algorithms in Python*

---

## 👨‍💻 Estrutura de Dados Utilizadas

### No Algoritmo

1. **Listas:** Armazenar vizinhos e histórico
2. **Tuplas:** Representar estados (imutáveis)
3. **Dicionários:** Mapeamentos em problemas específicos

### Nos Exemplos

- **N-Rainhas:** Lista representando posições das rainhas
- **TSP:** Lista representando ordem de visita das cidades
- **Otimização 2D:** Tuplas (x, y) para coordenadas

---

## 🎓 Uso na Apresentação

### Roteiro Sugerido (10-15 minutos)

1. **Introdução (2 min)**
   - Definição e analogia da montanha
   - Mostrar diagrama de fluxo (concepts.png)

2. **Potencialidades (2 min)**
   - Destacar simplicidade e eficiência
   - Mencionar aplicações práticas

3. **Limitações (2 min)**
   - Explicar máximos locais com visualization
   - Mostrar diferença entre função simples e complexa

4. **Demonstração Prática (3 min)**
   - Executar `python examples.py` ao vivo
   - Mostrar resultado do N-Rainhas no terminal

5. **Visualizações (2 min)**
   - Apresentar as 5 imagens geradas
   - Explicar convergência e trajetórias

6. **Comparação de Variantes (1 min)**
   - Mostrar comparison.png
   - Explicar diferenças

7. **Perguntas (1-2 min)**

---

## ✅ Checklist da Apresentação

- [x] Definição e objetivos (2,0 pontos)
- [x] Potencialidades (2,0 pontos)
- [x] Limitações (2,0 pontos)
- [x] Código funcionando (3,0 pontos)
- [x] Visualização gráfica (1,0 ponto)

**Total: 10,0 pontos** ✨

---

**Desenvolvido para a disciplina de Estrutura de Dados**
