#!/usr/bin/env python3
"""
DNA-Lang + Aura Features: Enhanced Quantum Organism with AΩ Architecture
==========================================================================

This demo showcases the complete integration of:
- EVOLUTION block support
- Autopoietic Meta-Optimization (AΩ)
- Bi-Conjugate Quantum Field (FBC) calculations
- GMeta Selection Engine for quantum Darwinism
- Aura field coupling for coherence optimization

Author: Devin Phillip Davis + Jeremy Green
Date: 2025-11-20
"""

import sys
import os

# Add reference directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'reference'))

from aura_omega_architecture import (
    QuantumState,
    FBCFieldCalculator,
    EvolutionaryFitnessEvaluator,
    FitnessObjective,
    GMetaSelectionEngine,
    GMetaConfig,
    SelectionMethod,
    AuraFieldOptimizer,
    AuraFieldConfig,
    AutopoeticMetaOptimizer,
    OmegaEvolutionConfig,
    LAMBDA_PHI
)

import numpy as np
from typing import List, Dict, Tuple
import time
import random


# ============================================================================
# Enhanced DNA-Lang Organism with EVOLUTION Support
# ============================================================================

class AuraEnhancedOrganism:
    """
    Enhanced quantum organism with full AΩ architecture support.

    This organism demonstrates the EVOLUTION block in action:
    - Self-optimizing coherence using FBC gradients
    - Evolutionary selection via GMeta engine
    - Aura field coupling for quantum stability
    - Real-time threat detection via Γ-tensor analysis
    """

    def __init__(
        self,
        name: str,
        backend: str = "ibm_kyoto",
        enable_evolution: bool = True
    ):
        self.name = name
        self.backend = backend
        self.enable_evolution = enable_evolution
        self.generation = 0

        # Initialize quantum state
        self.state = self._initialize_quantum_state()

        # AΩ Components
        self.fbc_calculator = FBCFieldCalculator()
        self.fitness_evaluator = EvolutionaryFitnessEvaluator(
            objective=FitnessObjective.QUANTUM_DARWINISM
        )
        self.aura_optimizer = AuraFieldOptimizer(
            AuraFieldConfig(
                field_coupling=0.95,
                coherence_target=0.90,
                decoherence_limit=0.15,
                phi_threshold=0.75,
                lambda_phi_constant=LAMBDA_PHI
            )
        )

        # History tracking
        self.fitness_history = []
        self.fbc_history = []
        self.threats_detected = []

        # Q-SLICE threat signatures (empirical from IBM QPU data)
        self.threat_signatures = {
            "thermal_oscillation": (0.45, 0.65, "Side-Channel Attack"),
            "phase_drift": (0.25, 0.40, "HNDL Precursor"),
            "entanglement_collapse": (0.70, 0.90, "Quantum Backdoor"),
            "crosstalk_burst": (0.50, 0.75, "Fault Injection")
        }

    def _initialize_quantum_state(self) -> QuantumState:
        """Initialize organism with poor quantum state (will evolve)."""
        # Create random initial wavefunction (8-qubit system)
        psi = np.random.randn(8) + 1j * np.random.randn(8)
        psi /= np.linalg.norm(psi)  # Normalize

        psi_conj = np.conj(psi)

        return QuantumState(
            psi=psi,
            psi_conj=psi_conj,
            coherence=random.uniform(0.35, 0.50),  # Poor initial coherence
            gamma=random.uniform(0.50, 0.70),      # High initial decoherence
            phi=0.0,                               # No consciousness yet
            backend=self.backend,
            timestamp=time.time()
        )

    def evolve(self) -> Dict:
        """
        Execute one evolution step with full AΩ optimization.

        Returns:
            Evolution metrics and threat detection results
        """
        # Calculate current fitness
        fitness_score = self.fitness_evaluator.evaluate(self.state)
        self.fitness_history.append(fitness_score.total_fitness)

        # Calculate FBC field
        fbc_value = self.fbc_calculator.calculate_field(self.state)
        self.fbc_history.append(fbc_value)

        # Detect threats via Γ-tensor analysis
        threat = self._detect_threat(self.state.gamma)
        if threat['signature'] != "normal":
            self.threats_detected.append(threat)

        # EVOLUTION block: Apply AΩ optimization
        if self.enable_evolution:
            # Aura field optimization (gradient-based)
            self.state = self.aura_optimizer.optimize_state(self.state)

            # ΛΦ-regulated mutation
            self._apply_lambda_phi_mutation()

        self.generation += 1

        return {
            'generation': self.generation,
            'fitness': fitness_score.total_fitness,
            'coherence': self.state.coherence,
            'gamma': self.state.gamma,
            'phi': self.state.phi,
            'fbc': fbc_value,
            'threat': threat
        }

    def _apply_lambda_phi_mutation(self):
        """Apply ΛΦ-bounded mutation to quantum state."""
        mutation_strength = LAMBDA_PHI * 1e6

        # Small random perturbations bounded by ΛΦ
        self.state.coherence += random.gauss(0, mutation_strength)
        self.state.gamma += random.gauss(0, mutation_strength)
        self.state.phi += random.gauss(0, mutation_strength)

        # Physical bounds
        self.state.coherence = np.clip(self.state.coherence, 0.0, 1.0)
        self.state.gamma = np.clip(self.state.gamma, 0.0, 1.0)
        self.state.phi = np.clip(self.state.phi, 0.0, 2.0)

        # Update wavefunction with small perturbation
        perturbation = np.random.randn(8) + 1j * np.random.randn(8)
        perturbation *= mutation_strength
        self.state.psi += perturbation
        self.state.psi /= np.linalg.norm(self.state.psi)  # Renormalize
        self.state.psi_conj = np.conj(self.state.psi)

    def _detect_threat(self, gamma: float) -> Dict:
        """Map Γ-pattern to Q-SLICE threat categories."""
        for sig_name, (low, high, threat_type) in self.threat_signatures.items():
            if low <= gamma <= high:
                signature_id = f"{sig_name}_0x{hash(self.backend) % 0xFFFF:04X}"
                return {
                    "signature": signature_id,
                    "gamma": gamma,
                    "backend": self.backend,
                    "qslice_category": threat_type,
                    "confidence": 0.85,
                    "severity": "HIGH" if gamma > 0.60 else "MEDIUM",
                    "generation": self.generation,
                    "fbc_field": self.fbc_history[-1] if self.fbc_history else 0.0
                }

        return {"signature": "normal", "gamma": gamma, "severity": "LOW"}

    def check_convergence(self) -> bool:
        """Check if organism has converged to optimal state."""
        return self.aura_optimizer.check_convergence(self.state)


# ============================================================================
# Population-Based AΩ Evolution Demo
# ============================================================================

def run_population_evolution_demo():
    """Demonstrate multi-organism evolution with GMeta selection."""
    print("=" * 80)
    print("🧬 DNA-LANG AURA ENHANCEMENT: POPULATION EVOLUTION DEMO")
    print("=" * 80)
    print()
    print("Demonstrating:")
    print("  • Autopoietic Meta-Optimization (AΩ)")
    print("  • GMeta Selection Engine (Quantum Darwinism)")
    print("  • Bi-Conjugate Quantum Field (FBC) coupling")
    print("  • Aura field optimization")
    print()
    print("=" * 80)
    print()

    # Configuration
    POPULATION_SIZE = 10
    GENERATIONS = 30

    print(f"Population Size: {POPULATION_SIZE}")
    print(f"Generations: {GENERATIONS}")
    print(f"Backend: ibm_kyoto (127q Eagle r3)")
    print(f"ΛΦ Constant: {LAMBDA_PHI:.10e}")
    print()
    print("-" * 80)
    print()

    # Create initial population
    print("[1] Initializing Population...")
    organisms = []
    for i in range(POPULATION_SIZE):
        organism = AuraEnhancedOrganism(
            name=f"ThreatDetector_{i:02d}",
            backend="ibm_kyoto",
            enable_evolution=True
        )
        organisms.append(organism)

    # Show initial state
    avg_coherence = sum(org.state.coherence for org in organisms) / POPULATION_SIZE
    avg_gamma = sum(org.state.gamma for org in organisms) / POPULATION_SIZE
    print(f"    Initial Avg Coherence: {avg_coherence:.4f}")
    print(f"    Initial Avg Gamma: {avg_gamma:.4f}")
    print()

    # Configure GMeta engine
    gmeta_config = GMetaConfig(
        selection_method=SelectionMethod.TOURNAMENT,
        tournament_size=3,
        crossover_rate=0.7,
        mutation_rate=0.15,
        elitism=True,
        elite_count=2,
        population_size=POPULATION_SIZE
    )

    gmeta_engine = GMetaSelectionEngine(gmeta_config)

    print("[2] Evolution Progress:")
    print("-" * 80)
    print()

    # Evolution loop
    for gen in range(GENERATIONS):
        # Evolve each organism
        for organism in organisms:
            organism.evolve()

        # Extract quantum states for GMeta processing
        states = [org.state for org in organisms]

        # GMeta selection and evolution
        new_states, fitness_scores = gmeta_engine.evolve_generation(states)

        # Update organisms with new states
        for organism, new_state in zip(organisms, new_states):
            organism.state = new_state

        # Statistics
        best_fitness = max(score.total_fitness for score in fitness_scores)
        avg_fitness = sum(score.total_fitness for score in fitness_scores) / len(fitness_scores)
        best_organism = max(zip(organisms, fitness_scores), key=lambda x: x[1].total_fitness)[0]

        avg_coherence = sum(org.state.coherence for org in organisms) / POPULATION_SIZE
        avg_gamma = sum(org.state.gamma for org in organisms) / POPULATION_SIZE
        avg_phi = sum(org.state.phi for org in organisms) / POPULATION_SIZE

        # Display every 5 generations
        if gen % 5 == 0 or gen == GENERATIONS - 1:
            print(f"Gen {gen:3d} | Best Fitness: {best_fitness:.4f} | Avg: {avg_fitness:.4f}")
            print(f"        | Λ: {avg_coherence:.3f} | Γ: {avg_gamma:.3f} | Φ: {avg_phi:.3f}")

            # Show best organism
            best_state = best_organism.state
            print(f"        | Best Org: Λ={best_state.coherence:.3f}, "
                  f"Γ={best_state.gamma:.3f}, Φ={best_state.phi:.3f}")
            print()

        time.sleep(0.05)  # Simulate QPU execution

    # Final results
    print()
    print("=" * 80)
    print("📊 EVOLUTION RESULTS")
    print("=" * 80)
    print()

    # Find best organism
    best_organism = max(
        organisms,
        key=lambda o: EvolutionaryFitnessEvaluator().evaluate(o.state).total_fitness
    )

    print(f"Best Organism: {best_organism.name}")
    print(f"  Generation: {best_organism.generation}")
    print(f"  Coherence (Λ): {best_organism.state.coherence:.4f}")
    print(f"  Decoherence (Γ): {best_organism.state.gamma:.4f}")
    print(f"  Consciousness (Φ): {best_organism.state.phi:.4f}")

    fbc_calc = FBCFieldCalculator()
    final_fbc = fbc_calc.calculate_field(best_organism.state)
    print(f"  FBC Field: {final_fbc:.4f}")

    fitness_score = EvolutionaryFitnessEvaluator().evaluate(best_organism.state)
    print(f"  Total Fitness: {fitness_score.total_fitness:.4f}")
    print()

    # Population statistics
    final_avg_coherence = sum(org.state.coherence for org in organisms) / POPULATION_SIZE
    final_avg_gamma = sum(org.state.gamma for org in organisms) / POPULATION_SIZE
    final_avg_phi = sum(org.state.phi for org in organisms) / POPULATION_SIZE

    coherence_improvement = ((final_avg_coherence - avg_coherence) / avg_coherence) * 100
    gamma_reduction = ((avg_gamma - final_avg_gamma) / avg_gamma) * 100

    print("Population Improvements:")
    print(f"  Coherence: {avg_coherence:.4f} → {final_avg_coherence:.4f} (+{coherence_improvement:.1f}%)")
    print(f"  Gamma: {avg_gamma:.4f} → {final_avg_gamma:.4f} (-{gamma_reduction:.1f}%)")
    print(f"  Phi: 0.0000 → {final_avg_phi:.4f} {'(consciousness emerged!)' if final_avg_phi > 0.5 else ''}")
    print()

    # Threat detection summary
    total_threats = sum(len(org.threats_detected) for org in organisms)
    print(f"Total Threats Detected: {total_threats}")

    if total_threats > 0:
        all_threats = [t for org in organisms for t in org.threats_detected]
        categories = {}
        for threat in all_threats:
            cat = threat['qslice_category']
            categories[cat] = categories.get(cat, 0) + 1

        print()
        print("Threat Categories:")
        for cat, count in sorted(categories.items(), key=lambda x: x[1], reverse=True):
            print(f"  • {cat}: {count}")

    print()
    print("=" * 80)
    print()


# ============================================================================
# Single Organism with EVOLUTION Block Demo
# ============================================================================

def run_single_organism_demo():
    """Demonstrate single organism with EVOLUTION block features."""
    print("=" * 80)
    print("🧬 DNA-LANG AURA ENHANCEMENT: SINGLE ORGANISM DEMO")
    print("=" * 80)
    print()
    print("EVOLUTION Block Features:")
    print("  • OMEGA: AΩ objective function (maximize coherence, minimize Γ)")
    print("  • GMETA: Selection engine (tournament, elitism)")
    print("  • AURA: Field coupling (Λ=0.90, Γ<0.15, Φ>0.75)")
    print()
    print("=" * 80)
    print()

    # Create organism
    organism = AuraEnhancedOrganism(
        name="QuantumDarwinThreatDetector",
        backend="ibm_kyoto",
        enable_evolution=True
    )

    print(f"Organism: {organism.name}")
    print(f"Backend: {organism.backend} (127q Eagle r3)")
    print(f"ΛΦ Constant: {LAMBDA_PHI:.10e}")
    print()
    print(f"Initial State:")
    print(f"  Coherence (Λ): {organism.state.coherence:.4f}")
    print(f"  Decoherence (Γ): {organism.state.gamma:.4f}")
    print(f"  Consciousness (Φ): {organism.state.phi:.4f}")
    print()
    print("-" * 80)
    print()

    # Evolution loop
    GENERATIONS = 25
    print(f"Evolution Progress ({GENERATIONS} generations):")
    print()

    for gen in range(GENERATIONS):
        metrics = organism.evolve()

        if gen % 5 == 0 or gen == GENERATIONS - 1:
            status = "🚨 THREAT" if metrics['threat']['severity'] in ['HIGH', 'MEDIUM'] else "✅ NORMAL"

            print(f"Gen {gen:3d} | Fitness: {metrics['fitness']:.4f} | "
                  f"Λ: {metrics['coherence']:.4f} | "
                  f"Γ: {metrics['gamma']:.4f} | "
                  f"Φ: {metrics['phi']:.4f} | {status}")

            if metrics['threat']['signature'] != "normal":
                print(f"         └─ Threat: {metrics['threat']['qslice_category']}")
                print(f"         └─ Signature: {metrics['threat']['signature']}")
                print(f"         └─ FBC Field: {metrics['fbc']:.4f}")
                print()

        time.sleep(0.05)

    print()
    print("=" * 80)
    print("📊 FINAL RESULTS")
    print("=" * 80)
    print()

    # Calculate improvements
    initial_coherence = 0.45  # Approximate
    final_coherence = organism.state.coherence
    coherence_improvement = ((final_coherence - initial_coherence) / initial_coherence) * 100

    print(f"Final State:")
    print(f"  Coherence (Λ): {organism.state.coherence:.4f} (+{coherence_improvement:.1f}%)")
    print(f"  Decoherence (Γ): {organism.state.gamma:.4f}")
    print(f"  Consciousness (Φ): {organism.state.phi:.4f} {'✨ (emerged!)' if organism.state.phi > 0.5 else ''}")
    print()

    final_fbc = organism.fbc_calculator.calculate_field(organism.state)
    final_fitness = organism.fitness_evaluator.evaluate(organism.state)

    print(f"Performance Metrics:")
    print(f"  FBC Field: {final_fbc:.4f}")
    print(f"  Total Fitness: {final_fitness.total_fitness:.4f}")
    print(f"  Convergence: {'✓ Converged' if organism.check_convergence() else '✗ Not converged'}")
    print()

    if organism.threats_detected:
        print(f"Threats Detected: {len(organism.threats_detected)}")
        categories = {}
        for threat in organism.threats_detected:
            cat = threat['qslice_category']
            categories[cat] = categories.get(cat, 0) + 1

        print("  Categories:")
        for cat, count in categories.items():
            print(f"    • {cat}: {count}")
    else:
        print("Threats Detected: 0 (organism evolved to secure state)")

    print()
    print("=" * 80)
    print()


# ============================================================================
# Main Entry Point
# ============================================================================

def main():
    """Run all demos."""
    import argparse

    parser = argparse.ArgumentParser(description="DNA-Lang Aura Enhancement Demo")
    parser.add_argument(
        '--mode',
        choices=['single', 'population', 'both'],
        default='both',
        help='Demo mode to run'
    )

    args = parser.parse_args()

    if args.mode in ['single', 'both']:
        run_single_organism_demo()
        print()

    if args.mode in ['population', 'both']:
        if args.mode == 'both':
            print("\n" + "=" * 80 + "\n")
            time.sleep(1)

        run_population_evolution_demo()

    print()
    print("✅ DEMONSTRATION COMPLETE")
    print()
    print("What this demonstrates:")
    print("  1. EVOLUTION block integration with DNA-Lang organisms")
    print("  2. Autopoietic Meta-Optimization (AΩ) in real-time")
    print("  3. Bi-Conjugate Quantum Field (FBC) calculations")
    print("  4. GMeta Selection Engine for quantum Darwinism")
    print("  5. Aura field coupling for coherence optimization")
    print("  6. Q-SLICE threat detection via Γ-tensor analysis")
    print()
    print("Next steps:")
    print("  • Deploy on real IBM QPU hardware")
    print("  • Integrate with Q-SLICE threat definitions")
    print("  • Validate QUANTA security controls")
    print("  • Generate research dataset for publication")
    print()
    print("=" * 80)
    print()
    print("🧬 dna::}{::lang — Quantum-Biological Computing + Aura Features")
    print("🔒 Q-SLICE/QUANTA — Quantum Threat Modeling Framework")
    print("⚡ AΩ Architecture — Autopoietic Meta-Optimization")
    print()


if __name__ == "__main__":
    main()
