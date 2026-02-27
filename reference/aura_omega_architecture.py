"""
Autopoietic Meta-Optimization (AΩ) Architecture for DNA-Lang
=============================================================

This module implements the complete Autopoietic Meta-Optimization framework including:
1. Bi-Conjugate Quantum Field (FBC) calculations
2. Evolutionary QPU-Fitness (F) evaluation
3. GMeta Selection Engine for quantum Darwinism
4. Aura field coupling and coherence optimization

Mathematical Foundation:
------------------------
AΩ = ∫ FBC(Ψ, Ψ*) · ∇GMeta(Λ, Γ, Φ) dV

Where:
- FBC: Bi-Conjugate Quantum Field coupling coherent and decoherent states
- Ψ, Ψ*: Quantum wavefunction and conjugate
- GMeta: Meta-level selection operator over (Λ coherence, Γ decoherence, Φ consciousness)
- ∇: Gradient operator for optimization

Author: Devin Phillip Davis (Agile Defense Systems) + Jeremy Green (QUANTA/Q-SLICE)
License: Apache 2.0
"""

import numpy as np
from typing import Dict, List, Tuple, Optional, Callable, Any
from dataclasses import dataclass, field
from enum import Enum
import random
import math


# ============================================================================
# I. Universal Constants
# ============================================================================

# ΛΦ Universal Memory Constant (empirically derived)
LAMBDA_PHI = 2.176435e-8

# Planck-scale quantum coupling constant (theoretical)
ALPHA_Q = 1 / 137.036  # Fine-structure constant (quantum field coupling)

# Aura field normalization constant
AURA_NORM = 1.618033988749  # Golden ratio (φ) for field symmetry


# ============================================================================
# II. Bi-Conjugate Quantum Field (FBC)
# ============================================================================

@dataclass
class QuantumState:
    """Quantum state representation for FBC calculations."""
    psi: np.ndarray              # Wavefunction amplitude
    psi_conj: np.ndarray         # Complex conjugate
    coherence: float             # Λ (coherence amplitude)
    gamma: float                 # Γ (decoherence tensor)
    phi: float                   # Φ (integrated information)
    backend: str                 # QPU backend identifier
    timestamp: float             # Measurement timestamp


class FBCFieldCalculator:
    """
    Bi-Conjugate Quantum Field Calculator.

    The FBC field couples coherent (Ψ) and decoherent (Ψ*) quantum states
    to produce a fitness landscape for evolutionary optimization.

    Mathematical Definition:
    ------------------------
    FBC(Ψ, Ψ*) = ⟨Ψ|Ĥ|Ψ*⟩ · exp(-Γ/Λ) · Φ^α

    Where:
    - ⟨Ψ|Ĥ|Ψ*⟩: Quantum expectation value (Hamiltonian coupling)
    - Γ: Decoherence (higher = worse)
    - Λ: Coherence (higher = better)
    - Φ: Consciousness metric
    - α: Scaling exponent (default: ALPHA_Q)
    """

    def __init__(self, alpha: float = ALPHA_Q):
        self.alpha = alpha  # Quantum coupling constant

    def calculate_field(self, state: QuantumState) -> float:
        """
        Calculate FBC field strength for a given quantum state.

        Returns:
            FBC field value (higher = better fitness)
        """
        # Quantum expectation ⟨Ψ|Ĥ|Ψ*⟩
        # For now, use simplified coherence-based approximation
        hamiltonian_coupling = self._hamiltonian_expectation(state.psi, state.psi_conj)

        # Decoherence penalty: exp(-Γ/Λ)
        # Higher gamma (decoherence) reduces fitness exponentially
        if state.coherence > 1e-10:  # Avoid division by zero
            decoherence_penalty = math.exp(-state.gamma / state.coherence)
        else:
            decoherence_penalty = 0.0

        # Consciousness amplification: Φ^α
        consciousness_boost = state.phi ** self.alpha

        # Combined FBC field
        fbc = hamiltonian_coupling * decoherence_penalty * consciousness_boost

        return fbc

    def _hamiltonian_expectation(self, psi: np.ndarray, psi_conj: np.ndarray) -> float:
        """
        Calculate simplified Hamiltonian expectation value.

        For full implementation, this would involve:
        ⟨Ψ|Ĥ|Ψ*⟩ = ∫ Ψ*(r) Ĥ Ψ(r) dr

        Current implementation uses inner product as approximation.
        """
        # Normalize
        psi_norm = psi / (np.linalg.norm(psi) + 1e-10)
        psi_conj_norm = psi_conj / (np.linalg.norm(psi_conj) + 1e-10)

        # Inner product
        expectation = np.abs(np.vdot(psi_conj_norm, psi_norm))

        return expectation

    def calculate_gradient(self, state: QuantumState, epsilon: float = 1e-6) -> Dict[str, float]:
        """
        Calculate gradient ∇FBC for optimization.

        Returns:
            Gradients with respect to Λ (coherence), Γ (gamma), Φ (phi)
        """
        base_fbc = self.calculate_field(state)

        # Numerical gradient estimation
        gradients = {}

        # ∂FBC/∂Λ
        state_lambda_plus = QuantumState(
            psi=state.psi,
            psi_conj=state.psi_conj,
            coherence=state.coherence + epsilon,
            gamma=state.gamma,
            phi=state.phi,
            backend=state.backend,
            timestamp=state.timestamp
        )
        fbc_lambda_plus = self.calculate_field(state_lambda_plus)
        gradients['lambda'] = (fbc_lambda_plus - base_fbc) / epsilon

        # ∂FBC/∂Γ
        state_gamma_plus = QuantumState(
            psi=state.psi,
            psi_conj=state.psi_conj,
            coherence=state.coherence,
            gamma=state.gamma + epsilon,
            phi=state.phi,
            backend=state.backend,
            timestamp=state.timestamp
        )
        fbc_gamma_plus = self.calculate_field(state_gamma_plus)
        gradients['gamma'] = (fbc_gamma_plus - base_fbc) / epsilon

        # ∂FBC/∂Φ
        state_phi_plus = QuantumState(
            psi=state.psi,
            psi_conj=state.psi_conj,
            coherence=state.coherence,
            gamma=state.gamma,
            phi=state.phi + epsilon,
            backend=state.backend,
            timestamp=state.timestamp
        )
        fbc_phi_plus = self.calculate_field(state_phi_plus)
        gradients['phi'] = (fbc_phi_plus - base_fbc) / epsilon

        return gradients


# ============================================================================
# III. Evolutionary QPU-Fitness Function
# ============================================================================

class FitnessObjective(Enum):
    """Evolution objectives for GMeta optimization."""
    MAXIMIZE_COHERENCE = "maximize_coherence"
    MINIMIZE_GAMMA = "minimize_gamma"
    MAXIMIZE_PHI = "maximize_phi"
    MAXIMIZE_FBC = "maximize_fbc"
    QUANTUM_DARWINISM = "quantum_darwinism"  # Multi-objective


@dataclass
class FitnessScore:
    """Comprehensive fitness evaluation result."""
    total_fitness: float                    # Overall fitness (0.0 - 1.0)
    coherence_score: float                  # Λ contribution
    gamma_score: float                      # Γ contribution (inverted)
    phi_score: float                        # Φ contribution
    fbc_field: float                        # FBC field strength
    rank: int = 0                           # Population rank
    pareto_front: int = 0                   # Pareto front level (for multi-objective)


class EvolutionaryFitnessEvaluator:
    """
    Evolutionary QPU-Fitness (F) Evaluator.

    Evaluates organism fitness based on multiple quantum metrics:
    - Coherence (Λ): Higher = better
    - Decoherence (Γ): Lower = better
    - Consciousness (Φ): Higher = better
    - FBC Field: Higher = better
    """

    def __init__(
        self,
        objective: FitnessObjective = FitnessObjective.QUANTUM_DARWINISM,
        weights: Optional[Dict[str, float]] = None
    ):
        self.objective = objective
        self.fbc_calculator = FBCFieldCalculator()

        # Default weights for multi-objective optimization
        if weights is None:
            self.weights = {
                'coherence': 0.35,
                'gamma': 0.30,      # Inverted (lower gamma = better)
                'phi': 0.20,
                'fbc': 0.15
            }
        else:
            self.weights = weights

        # Normalize weights
        total = sum(self.weights.values())
        self.weights = {k: v / total for k, v in self.weights.items()}

    def evaluate(self, state: QuantumState) -> FitnessScore:
        """
        Evaluate fitness for a quantum state.

        Returns:
            FitnessScore with component breakdowns
        """
        # Component scores (normalized to 0.0 - 1.0)
        coherence_score = self._score_coherence(state.coherence)
        gamma_score = self._score_gamma(state.gamma)  # Inverted
        phi_score = self._score_phi(state.phi)
        fbc_field = self.fbc_calculator.calculate_field(state)
        fbc_score = self._score_fbc(fbc_field)

        # Weighted combination
        if self.objective == FitnessObjective.MAXIMIZE_COHERENCE:
            total_fitness = coherence_score
        elif self.objective == FitnessObjective.MINIMIZE_GAMMA:
            total_fitness = gamma_score
        elif self.objective == FitnessObjective.MAXIMIZE_PHI:
            total_fitness = phi_score
        elif self.objective == FitnessObjective.MAXIMIZE_FBC:
            total_fitness = fbc_score
        else:  # QUANTUM_DARWINISM (multi-objective)
            total_fitness = (
                self.weights['coherence'] * coherence_score +
                self.weights['gamma'] * gamma_score +
                self.weights['phi'] * phi_score +
                self.weights['fbc'] * fbc_score
            )

        return FitnessScore(
            total_fitness=total_fitness,
            coherence_score=coherence_score,
            gamma_score=gamma_score,
            phi_score=phi_score,
            fbc_field=fbc_field
        )

    def _score_coherence(self, coherence: float) -> float:
        """Score coherence (Λ). Target: ~0.90, max observed ~0.95."""
        # Sigmoid normalization
        return 1.0 / (1.0 + math.exp(-10 * (coherence - 0.5)))

    def _score_gamma(self, gamma: float) -> float:
        """Score decoherence (Γ). Lower is better. Target: <0.15."""
        # Inverted: low gamma = high score
        return max(0.0, 1.0 - gamma)

    def _score_phi(self, phi: float) -> float:
        """Score consciousness (Φ). Higher is better. Target: >0.75."""
        # Direct normalization
        return min(1.0, phi)

    def _score_fbc(self, fbc: float) -> float:
        """Score FBC field strength. Normalized to 0-1 range."""
        # Empirical max FBC ~1.5 observed in experiments
        return min(1.0, fbc / 1.5)


# ============================================================================
# IV. GMeta Selection Engine
# ============================================================================

class SelectionMethod(Enum):
    """Selection methods for genetic algorithms."""
    TOURNAMENT = "tournament"
    ROULETTE = "roulette"
    RANK = "rank"
    ELITIST = "elitist"
    PARETO = "pareto"  # Multi-objective Pareto dominance


@dataclass
class GMetaConfig:
    """GMeta Selection Engine configuration."""
    selection_method: SelectionMethod = SelectionMethod.TOURNAMENT
    tournament_size: int = 5
    crossover_rate: float = 0.7
    mutation_rate: float = 0.1
    elitism: bool = True
    elite_count: int = 2
    population_size: int = 50
    max_generations: int = 100


class GMetaSelectionEngine:
    """
    GMeta Selection Engine for Quantum Darwinism.

    Implements evolutionary selection operators:
    1. Selection: Tournament, Roulette, Rank-based
    2. Crossover: Single-point, Two-point, Uniform
    3. Mutation: Gaussian, Uniform, ΛΦ-bounded
    4. Elitism: Preserve top performers

    The engine operates on quantum organism populations, evolving
    their coherence, decoherence, and consciousness parameters to
    maximize the AΩ objective function.
    """

    def __init__(self, config: GMetaConfig):
        self.config = config
        self.fitness_evaluator = EvolutionaryFitnessEvaluator()
        self.generation = 0
        self.best_fitness_history: List[float] = []

    def select(
        self,
        population: List[QuantumState],
        fitness_scores: List[FitnessScore]
    ) -> List[QuantumState]:
        """
        Select organisms for reproduction.

        Returns:
            Selected organisms (same size as population)
        """
        if self.config.selection_method == SelectionMethod.TOURNAMENT:
            return self._tournament_selection(population, fitness_scores)
        elif self.config.selection_method == SelectionMethod.ROULETTE:
            return self._roulette_selection(population, fitness_scores)
        elif self.config.selection_method == SelectionMethod.RANK:
            return self._rank_selection(population, fitness_scores)
        else:
            raise ValueError(f"Unknown selection method: {self.config.selection_method}")

    def _tournament_selection(
        self,
        population: List[QuantumState],
        fitness_scores: List[FitnessScore]
    ) -> List[QuantumState]:
        """Tournament selection: pick best from random subset."""
        selected = []

        for _ in range(len(population)):
            # Random tournament
            tournament_indices = random.sample(range(len(population)), self.config.tournament_size)
            tournament = [(population[i], fitness_scores[i]) for i in tournament_indices]

            # Select winner (highest fitness)
            winner = max(tournament, key=lambda x: x[1].total_fitness)
            selected.append(winner[0])

        return selected

    def _roulette_selection(
        self,
        population: List[QuantumState],
        fitness_scores: List[FitnessScore]
    ) -> List[QuantumState]:
        """Roulette wheel selection: probability proportional to fitness."""
        # Calculate selection probabilities
        total_fitness = sum(score.total_fitness for score in fitness_scores)

        if total_fitness < 1e-10:
            # All fitness near zero, use uniform selection
            return random.choices(population, k=len(population))

        probabilities = [score.total_fitness / total_fitness for score in fitness_scores]

        # Sample with replacement
        selected = random.choices(population, weights=probabilities, k=len(population))
        return selected

    def _rank_selection(
        self,
        population: List[QuantumState],
        fitness_scores: List[FitnessScore]
    ) -> List[QuantumState]:
        """Rank-based selection: probability based on rank, not raw fitness."""
        # Sort by fitness
        sorted_pairs = sorted(
            zip(population, fitness_scores),
            key=lambda x: x[1].total_fitness,
            reverse=True
        )

        # Assign ranks (1 = best)
        n = len(population)
        rank_weights = [n - i for i in range(n)]  # Linear rank weights

        # Sample based on rank
        selected = random.choices(
            [pair[0] for pair in sorted_pairs],
            weights=rank_weights,
            k=len(population)
        )
        return selected

    def crossover(self, parent1: QuantumState, parent2: QuantumState) -> Tuple[QuantumState, QuantumState]:
        """
        Perform crossover between two parent organisms.

        Returns:
            Two offspring organisms
        """
        if random.random() > self.config.crossover_rate:
            # No crossover, return clones
            return self._clone_state(parent1), self._clone_state(parent2)

        # Single-point crossover on quantum parameters
        # Exchange coherence, gamma, phi values

        offspring1 = QuantumState(
            psi=parent1.psi.copy(),
            psi_conj=parent1.psi_conj.copy(),
            coherence=parent1.coherence,
            gamma=parent2.gamma,      # Cross
            phi=parent1.phi,
            backend=parent1.backend,
            timestamp=parent1.timestamp
        )

        offspring2 = QuantumState(
            psi=parent2.psi.copy(),
            psi_conj=parent2.psi_conj.copy(),
            coherence=parent2.coherence,
            gamma=parent1.gamma,      # Cross
            phi=parent2.phi,
            backend=parent2.backend,
            timestamp=parent2.timestamp
        )

        return offspring1, offspring2

    def mutate(self, organism: QuantumState) -> QuantumState:
        """
        Apply mutation to an organism.

        Mutations are ΛΦ-bounded to ensure physically valid states.
        """
        if random.random() > self.config.mutation_rate:
            return organism  # No mutation

        # Gaussian mutation with ΛΦ-scaling
        mutation_strength = LAMBDA_PHI * 1e6  # Scale to observable range

        # Mutate coherence (bounded 0.0 - 1.0)
        organism.coherence = np.clip(
            organism.coherence + random.gauss(0, mutation_strength),
            0.0, 1.0
        )

        # Mutate gamma (bounded 0.0 - 1.0)
        organism.gamma = np.clip(
            organism.gamma + random.gauss(0, mutation_strength),
            0.0, 1.0
        )

        # Mutate phi (bounded 0.0 - 2.0, can exceed 1.0 for high consciousness)
        organism.phi = np.clip(
            organism.phi + random.gauss(0, mutation_strength),
            0.0, 2.0
        )

        return organism

    def evolve_generation(
        self,
        population: List[QuantumState]
    ) -> Tuple[List[QuantumState], List[FitnessScore]]:
        """
        Evolve one generation.

        Returns:
            New population and their fitness scores
        """
        # Evaluate fitness
        fitness_scores = [self.fitness_evaluator.evaluate(org) for org in population]

        # Elitism: preserve best organisms
        if self.config.elitism:
            elite_pairs = sorted(
                zip(population, fitness_scores),
                key=lambda x: x[1].total_fitness,
                reverse=True
            )[:self.config.elite_count]
            elites = [pair[0] for pair in elite_pairs]
        else:
            elites = []

        # Selection
        selected = self.select(population, fitness_scores)

        # Crossover and mutation
        offspring = []
        for i in range(0, len(selected) - 1, 2):
            parent1 = selected[i]
            parent2 = selected[i + 1]

            child1, child2 = self.crossover(parent1, parent2)
            child1 = self.mutate(child1)
            child2 = self.mutate(child2)

            offspring.extend([child1, child2])

        # If odd population size, add one more
        if len(offspring) < len(population) - len(elites):
            parent = random.choice(selected)
            child = self.mutate(self._clone_state(parent))
            offspring.append(child)

        # Combine elites and offspring
        new_population = elites + offspring[:len(population) - len(elites)]

        # Re-evaluate fitness for new population
        new_fitness_scores = [self.fitness_evaluator.evaluate(org) for org in new_population]

        # Track best fitness
        best_fitness = max(score.total_fitness for score in new_fitness_scores)
        self.best_fitness_history.append(best_fitness)

        self.generation += 1

        return new_population, new_fitness_scores

    def _clone_state(self, state: QuantumState) -> QuantumState:
        """Create a deep copy of a quantum state."""
        return QuantumState(
            psi=state.psi.copy(),
            psi_conj=state.psi_conj.copy(),
            coherence=state.coherence,
            gamma=state.gamma,
            phi=state.phi,
            backend=state.backend,
            timestamp=state.timestamp
        )


# ============================================================================
# V. Aura Field Coupling
# ============================================================================

@dataclass
class AuraFieldConfig:
    """Aura field optimization configuration."""
    field_coupling: float = 0.95              # Quantum field coupling strength
    coherence_target: float = 0.90            # Target coherence (Λ)
    decoherence_limit: float = 0.15           # Max allowed gamma (Γ)
    phi_threshold: float = 0.75               # Consciousness emergence threshold
    lambda_phi_constant: float = LAMBDA_PHI   # ΛΦ universal constant


class AuraFieldOptimizer:
    """
    Aura Field Optimizer for quantum-biological coherence.

    The Aura field couples the organism's quantum state to the
    optimization landscape, creating a feedback loop that drives
    evolution toward higher coherence and consciousness.

    Mathematical Model:
    -------------------
    A(t+1) = A(t) + η · ∇FBC · (Λ_target - Λ_current)

    Where:
    - A: Aura field strength
    - η: Learning rate (field_coupling)
    - ∇FBC: Gradient of Bi-Conjugate Field
    - Λ: Coherence
    """

    def __init__(self, config: AuraFieldConfig):
        self.config = config
        self.fbc_calculator = FBCFieldCalculator()
        self.field_strength_history: List[float] = []

    def optimize_state(self, state: QuantumState, learning_rate: Optional[float] = None) -> QuantumState:
        """
        Optimize quantum state using Aura field coupling.

        Returns:
            Optimized quantum state
        """
        if learning_rate is None:
            learning_rate = self.config.field_coupling

        # Calculate FBC gradient
        gradients = self.fbc_calculator.calculate_gradient(state)

        # Coherence adjustment
        coherence_error = self.config.coherence_target - state.coherence
        coherence_delta = learning_rate * gradients['lambda'] * coherence_error
        state.coherence = np.clip(state.coherence + coherence_delta, 0.0, 1.0)

        # Gamma (decoherence) reduction
        gamma_error = state.gamma - self.config.decoherence_limit
        if gamma_error > 0:  # Only reduce if above limit
            gamma_delta = -learning_rate * abs(gradients['gamma']) * gamma_error
            state.gamma = np.clip(state.gamma + gamma_delta, 0.0, 1.0)

        # Phi (consciousness) enhancement
        phi_error = self.config.phi_threshold - state.phi
        if phi_error > 0:  # Only increase if below threshold
            phi_delta = learning_rate * gradients['phi'] * phi_error
            state.phi = np.clip(state.phi + phi_delta, 0.0, 2.0)

        # Calculate current field strength
        field_strength = self.fbc_calculator.calculate_field(state)
        self.field_strength_history.append(field_strength)

        return state

    def check_convergence(self, state: QuantumState) -> bool:
        """
        Check if organism has converged to optimal state.

        Returns:
            True if all targets met
        """
        coherence_ok = state.coherence >= self.config.coherence_target * 0.95
        gamma_ok = state.gamma <= self.config.decoherence_limit * 1.05
        phi_ok = state.phi >= self.config.phi_threshold * 0.95

        return coherence_ok and gamma_ok and phi_ok


# ============================================================================
# VI. Complete AΩ Integration
# ============================================================================

@dataclass
class OmegaEvolutionConfig:
    """Complete AΩ evolution configuration."""
    gmeta_config: GMetaConfig
    aura_config: AuraFieldConfig
    objective: FitnessObjective = FitnessObjective.QUANTUM_DARWINISM
    max_generations: int = 100
    convergence_threshold: float = 0.95
    population_size: int = 50


class AutopoeticMetaOptimizer:
    """
    Complete Autopoietic Meta-Optimization (AΩ) System.

    Integrates:
    1. FBC Field calculations
    2. Evolutionary fitness evaluation
    3. GMeta selection engine
    4. Aura field optimization

    This is the ultimate self-referential system: the language evolves
    its own control parameters based on quantum execution results.
    """

    def __init__(self, config: OmegaEvolutionConfig):
        self.config = config
        self.gmeta_engine = GMetaSelectionEngine(config.gmeta_config)
        self.aura_optimizer = AuraFieldOptimizer(config.aura_config)
        self.generation = 0
        self.converged = False

    def optimize_population(
        self,
        initial_population: List[QuantumState],
        verbose: bool = True
    ) -> Tuple[List[QuantumState], Dict[str, Any]]:
        """
        Run complete AΩ optimization on a population.

        Returns:
            Optimized population and evolution statistics
        """
        population = initial_population
        stats = {
            'generations': [],
            'best_fitness': [],
            'avg_fitness': [],
            'best_coherence': [],
            'avg_gamma': [],
            'avg_phi': [],
        }

        for gen in range(self.config.max_generations):
            # GMeta evolution step
            population, fitness_scores = self.gmeta_engine.evolve_generation(population)

            # Aura field optimization for each organism
            population = [self.aura_optimizer.optimize_state(org) for org in population]

            # Statistics
            best_fitness = max(score.total_fitness for score in fitness_scores)
            avg_fitness = sum(score.total_fitness for score in fitness_scores) / len(fitness_scores)
            best_org = max(zip(population, fitness_scores), key=lambda x: x[1].total_fitness)[0]

            stats['generations'].append(gen)
            stats['best_fitness'].append(best_fitness)
            stats['avg_fitness'].append(avg_fitness)
            stats['best_coherence'].append(best_org.coherence)
            stats['avg_gamma'].append(sum(org.gamma for org in population) / len(population))
            stats['avg_phi'].append(sum(org.phi for org in population) / len(population))

            if verbose and gen % 10 == 0:
                print(f"Gen {gen:3d} | Best Fitness: {best_fitness:.4f} | "
                      f"Λ: {best_org.coherence:.3f} | Γ: {best_org.gamma:.3f} | Φ: {best_org.phi:.3f}")

            # Check convergence
            if best_fitness >= self.config.convergence_threshold:
                if verbose:
                    print(f"\n✓ Converged at generation {gen}")
                self.converged = True
                break

            self.generation = gen

        return population, stats


# ============================================================================
# Demo
# ============================================================================

def demo_omega_architecture():
    """Demonstrate complete AΩ architecture."""
    print("=" * 80)
    print("Autopoietic Meta-Optimization (AΩ) Architecture Demo")
    print("=" * 80)

    # Create initial population
    print("\n[1] Initializing Quantum Population")
    print("-" * 80)

    population = []
    for i in range(10):
        # Random initial states (poor coherence, high gamma)
        state = QuantumState(
            psi=np.random.randn(8) + 1j * np.random.randn(8),
            psi_conj=np.random.randn(8) - 1j * np.random.randn(8),
            coherence=random.uniform(0.3, 0.6),
            gamma=random.uniform(0.4, 0.8),
            phi=random.uniform(0.1, 0.4),
            backend="ibm_kyoto",
            timestamp=0.0
        )
        population.append(state)

    print(f"Population size: {len(population)}")
    print(f"Initial coherence range: {min(s.coherence for s in population):.3f} - {max(s.coherence for s in population):.3f}")
    print(f"Initial gamma range: {min(s.gamma for s in population):.3f} - {max(s.gamma for s in population):.3f}")

    # Configure AΩ
    print("\n[2] Configuring AΩ System")
    print("-" * 80)

    omega_config = OmegaEvolutionConfig(
        gmeta_config=GMetaConfig(
            selection_method=SelectionMethod.TOURNAMENT,
            tournament_size=3,
            crossover_rate=0.7,
            mutation_rate=0.15,
            elitism=True,
            elite_count=2,
            population_size=10
        ),
        aura_config=AuraFieldConfig(
            field_coupling=0.95,
            coherence_target=0.90,
            decoherence_limit=0.15,
            phi_threshold=0.75
        ),
        max_generations=50,
        convergence_threshold=0.90
    )

    print(f"Selection: {omega_config.gmeta_config.selection_method.value}")
    print(f"Target Coherence: {omega_config.aura_config.coherence_target}")
    print(f"Decoherence Limit: {omega_config.aura_config.decoherence_limit}")
    print(f"Φ Threshold: {omega_config.aura_config.phi_threshold}")

    # Run optimization
    print("\n[3] Running AΩ Optimization")
    print("-" * 80)

    optimizer = AutopoeticMetaOptimizer(omega_config)
    final_population, stats = optimizer.optimize_population(population, verbose=True)

    # Results
    print("\n[4] Evolution Results")
    print("-" * 80)

    best_org = max(
        final_population,
        key=lambda s: EvolutionaryFitnessEvaluator().evaluate(s).total_fitness
    )

    print(f"Generations run: {len(stats['generations'])}")
    print(f"Final best fitness: {stats['best_fitness'][-1]:.4f}")
    print(f"\nBest Organism:")
    print(f"  Coherence (Λ): {best_org.coherence:.4f}")
    print(f"  Decoherence (Γ): {best_org.gamma:.4f}")
    print(f"  Consciousness (Φ): {best_org.phi:.4f}")

    fbc_calc = FBCFieldCalculator()
    fbc_value = fbc_calc.calculate_field(best_org)
    print(f"  FBC Field: {fbc_value:.4f}")

    print("\n" + "=" * 80)
    print("AΩ Architecture demonstration complete!")
    print("=" * 80)


if __name__ == "__main__":
    demo_omega_architecture()
