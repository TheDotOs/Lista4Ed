"""
Implementação do algoritmo Hill Climbing
Estrutura de Dados - Projeto sobre Hill Climbing
"""

import random
import copy
from typing import Callable, List, Tuple, Any
from abc import ABC, abstractmethod


class HillClimbingBase(ABC):
    """Classe base para implementações de Hill Climbing"""
    
    def __init__(self, max_iterations: int = 1000):
        self.max_iterations = max_iterations
        self.history = []  # Histórico de estados e scores
        
    @abstractmethod
    def climb(self, initial_state: Any, objective_function: Callable) -> Tuple[Any, float]:
        """Método abstrato para implementar o algoritmo"""
        pass
    
    def get_history(self) -> List[Tuple[Any, float]]:
        """Retorna o histórico de estados visitados"""
        return self.history


class SimpleHillClimbing(HillClimbingBase):
    """
    Simple Hill Climbing: aceita o primeiro vizinho melhor encontrado
    """
    
    def climb(self, initial_state: Any, objective_function: Callable,
              get_neighbors: Callable) -> Tuple[Any, float]:
        """
        Executa Simple Hill Climbing
        
        Args:
            initial_state: Estado inicial
            objective_function: Função que avalia a qualidade do estado
            get_neighbors: Função que retorna vizinhos de um estado
            
        Returns:
            Tupla (melhor_estado, melhor_score)
        """
        current_state = initial_state
        current_score = objective_function(current_state)
        self.history = [(copy.deepcopy(current_state), current_score)]
        
        for iteration in range(self.max_iterations):
            neighbors = get_neighbors(current_state)
            
            # Procura o primeiro vizinho melhor
            found_better = False
            for neighbor in neighbors:
                neighbor_score = objective_function(neighbor)
                
                if neighbor_score > current_score:
                    current_state = neighbor
                    current_score = neighbor_score
                    self.history.append((copy.deepcopy(current_state), current_score))
                    found_better = True
                    break
            
            # Se não encontrou vizinho melhor, parar
            if not found_better:
                break
                
        return current_state, current_score


class SteepestAscentHillClimbing(HillClimbingBase):
    """
    Steepest-Ascent Hill Climbing: avalia todos os vizinhos e escolhe o melhor
    """
    
    def climb(self, initial_state: Any, objective_function: Callable,
              get_neighbors: Callable) -> Tuple[Any, float]:
        """
        Executa Steepest-Ascent Hill Climbing
        
        Args:
            initial_state: Estado inicial
            objective_function: Função que avalia a qualidade do estado
            get_neighbors: Função que retorna vizinhos de um estado
            
        Returns:
            Tupla (melhor_estado, melhor_score)
        """
        current_state = initial_state
        current_score = objective_function(current_state)
        self.history = [(copy.deepcopy(current_state), current_score)]
        
        for iteration in range(self.max_iterations):
            neighbors = get_neighbors(current_state)
            
            # Avalia todos os vizinhos
            best_neighbor = None
            best_neighbor_score = current_score
            
            for neighbor in neighbors:
                neighbor_score = objective_function(neighbor)
                
                if neighbor_score > best_neighbor_score:
                    best_neighbor = neighbor
                    best_neighbor_score = neighbor_score
            
            # Se encontrou um vizinho melhor, move para ele
            if best_neighbor is not None:
                current_state = best_neighbor
                current_score = best_neighbor_score
                self.history.append((copy.deepcopy(current_state), current_score))
            else:
                # Máximo local alcançado
                break
                
        return current_state, current_score


class StochasticHillClimbing(HillClimbingBase):
    """
    Stochastic Hill Climbing: escolhe aleatoriamente entre vizinhos melhores
    """
    
    def climb(self, initial_state: Any, objective_function: Callable,
              get_neighbors: Callable) -> Tuple[Any, float]:
        """
        Executa Stochastic Hill Climbing
        
        Args:
            initial_state: Estado inicial
            objective_function: Função que avalia a qualidade do estado
            get_neighbors: Função que retorna vizinhos de um estado
            
        Returns:
            Tupla (melhor_estado, melhor_score)
        """
        current_state = initial_state
        current_score = objective_function(current_state)
        self.history = [(copy.deepcopy(current_state), current_score)]
        
        for iteration in range(self.max_iterations):
            neighbors = get_neighbors(current_state)
            
            # Coleta todos os vizinhos melhores
            better_neighbors = []
            for neighbor in neighbors:
                neighbor_score = objective_function(neighbor)
                if neighbor_score > current_score:
                    better_neighbors.append((neighbor, neighbor_score))
            
            # Se há vizinhos melhores, escolhe um aleatoriamente
            if better_neighbors:
                current_state, current_score = random.choice(better_neighbors)
                self.history.append((copy.deepcopy(current_state), current_score))
            else:
                # Máximo local alcançado
                break
                
        return current_state, current_score


class RandomRestartHillClimbing:
    """
    Random-Restart Hill Climbing: executa hill climbing múltiplas vezes
    com diferentes estados iniciais para escapar de máximos locais
    """
    
    def __init__(self, hill_climber: HillClimbingBase, num_restarts: int = 10):
        self.hill_climber = hill_climber
        self.num_restarts = num_restarts
        self.all_histories = []
        
    def climb(self, generate_initial_state: Callable, objective_function: Callable,
              get_neighbors: Callable) -> Tuple[Any, float]:
        """
        Executa Random-Restart Hill Climbing
        
        Args:
            generate_initial_state: Função que gera um estado inicial aleatório
            objective_function: Função que avalia a qualidade do estado
            get_neighbors: Função que retorna vizinhos de um estado
            
        Returns:
            Tupla (melhor_estado_global, melhor_score_global)
        """
        best_state = None
        best_score = float('-inf')
        
        for restart in range(self.num_restarts):
            initial_state = generate_initial_state()
            state, score = self.hill_climber.climb(initial_state, objective_function, get_neighbors)
            self.all_histories.append(self.hill_climber.get_history())
            
            if score > best_score:
                best_state = state
                best_score = score
                
        return best_state, best_score
    
    def get_all_histories(self) -> List[List[Tuple[Any, float]]]:
        """Retorna o histórico de todas as execuções"""
        return self.all_histories
