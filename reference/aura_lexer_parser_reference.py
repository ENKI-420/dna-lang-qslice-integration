"""
DNA-Lang Compiler Enhancement: Aura EVOLUTION Block Reference Implementation
=============================================================================

This module provides a reference implementation for integrating the EVOLUTION block
and Autopoietic Meta-Optimization (AΩ) architecture into the DNA-Lang compiler.

Author: Devin Phillip Davis (Agile Defense Systems) + Jeremy Green (QUANTA/Q-SLICE)
License: Apache 2.0
"""

from enum import Enum, auto
from dataclasses import dataclass
from typing import List, Dict, Any, Optional, Tuple
import re


# ============================================================================
# I. LEXER ENHANCEMENT: EVOLUTION Keyword
# ============================================================================

class TokenType(Enum):
    """Extended token types for DNA-Lang with Aura features."""

    # Original DNA-Lang tokens
    ORGANISM = auto()
    DNA = auto()
    GENOME = auto()
    GENE = auto()
    TRAITS = auto()
    MUTATIONS = auto()
    QUANTUM = auto()

    # Aura Enhancement: EVOLUTION block
    EVOLUTION = auto()

    # Aura Meta-Optimization keywords
    OMEGA = auto()              # AΩ objective function
    FITNESS = auto()            # Evolutionary QPU-Fitness (F)
    FBC = auto()                # Bi-Conjugate Quantum Field
    GMETA = auto()              # GMeta Selection Engine
    AURA = auto()               # Aura field optimization

    # Evolution operators
    SELECT = auto()             # Selection operator
    CROSSOVER = auto()          # Genetic crossover
    MUTATE = auto()             # Mutation operator
    OPTIMIZE = auto()           # Optimization directive

    # Quantum evolution parameters
    COHERENCE_TARGET = auto()   # Target coherence level
    DECOHERENCE_LIMIT = auto()  # Maximum allowed Γ
    PHI_THRESHOLD = auto()      # Consciousness emergence threshold

    # Structural tokens
    LBRACE = auto()
    RBRACE = auto()
    LPAREN = auto()
    RPAREN = auto()
    COMMA = auto()
    SEMICOLON = auto()
    COLON = auto()
    EQUALS = auto()

    # Literals
    IDENTIFIER = auto()
    NUMBER = auto()
    STRING = auto()

    # Special
    EOF = auto()
    NEWLINE = auto()


@dataclass
class Token:
    """Token representation."""
    type: TokenType
    value: Any
    line: int
    column: int


class AuraLexer:
    """
    Enhanced DNA-Lang Lexer with EVOLUTION block support.

    This lexer extends the original DNA-Lang keyword set to include:
    - EVOLUTION: Meta-optimization block
    - AΩ (OMEGA): Autopoietic objective function
    - FBC: Bi-Conjugate Quantum Field
    - GMETA: Selection engine
    """

    # Extended keyword mapping
    KEYWORDS = {
        # Original DNA-Lang
        'ORGANISM': TokenType.ORGANISM,
        'DNA': TokenType.DNA,
        'GENOME': TokenType.GENOME,
        'GENE': TokenType.GENE,
        'TRAITS': TokenType.TRAITS,
        'MUTATIONS': TokenType.MUTATIONS,
        'QUANTUM': TokenType.QUANTUM,

        # Aura Enhancement
        'EVOLUTION': TokenType.EVOLUTION,
        'OMEGA': TokenType.OMEGA,
        'AΩ': TokenType.OMEGA,  # Support Unicode symbol
        'FITNESS': TokenType.FITNESS,
        'FBC': TokenType.FBC,
        'GMETA': TokenType.GMETA,
        'AURA': TokenType.AURA,

        # Evolution operators
        'SELECT': TokenType.SELECT,
        'CROSSOVER': TokenType.CROSSOVER,
        'MUTATE': TokenType.MUTATE,
        'OPTIMIZE': TokenType.OPTIMIZE,

        # Quantum parameters
        'COHERENCE_TARGET': TokenType.COHERENCE_TARGET,
        'DECOHERENCE_LIMIT': TokenType.DECOHERENCE_LIMIT,
        'PHI_THRESHOLD': TokenType.PHI_THRESHOLD,
    }

    def __init__(self, source: str):
        self.source = source
        self.pos = 0
        self.line = 1
        self.column = 1
        self.tokens: List[Token] = []

    def tokenize(self) -> List[Token]:
        """Tokenize the source code."""
        while self.pos < len(self.source):
            self._skip_whitespace()

            if self.pos >= len(self.source):
                break

            # Skip comments
            if self._peek() == '#':
                self._skip_comment()
                continue

            # Identifiers and keywords
            if self._peek().isalpha() or self._peek() in ('_', 'Ω'):
                self._read_identifier()
            # Numbers
            elif self._peek().isdigit() or self._peek() == '.':
                self._read_number()
            # Strings
            elif self._peek() in ('"', "'"):
                self._read_string()
            # Operators and delimiters
            elif self._peek() == '{':
                self._add_token(TokenType.LBRACE, '{')
                self._advance()
            elif self._peek() == '}':
                self._add_token(TokenType.RBRACE, '}')
                self._advance()
            elif self._peek() == '(':
                self._add_token(TokenType.LPAREN, '(')
                self._advance()
            elif self._peek() == ')':
                self._add_token(TokenType.RPAREN, ')')
                self._advance()
            elif self._peek() == ',':
                self._add_token(TokenType.COMMA, ',')
                self._advance()
            elif self._peek() == ';':
                self._add_token(TokenType.SEMICOLON, ';')
                self._advance()
            elif self._peek() == ':':
                self._add_token(TokenType.COLON, ':')
                self._advance()
            elif self._peek() == '=':
                self._add_token(TokenType.EQUALS, '=')
                self._advance()
            else:
                raise SyntaxError(f"Unexpected character '{self._peek()}' at line {self.line}, column {self.column}")

        self._add_token(TokenType.EOF, None)
        return self.tokens

    def _peek(self, offset: int = 0) -> str:
        """Peek at character at current position + offset."""
        pos = self.pos + offset
        if pos < len(self.source):
            return self.source[pos]
        return '\0'

    def _advance(self) -> str:
        """Advance to next character."""
        if self.pos < len(self.source):
            char = self.source[self.pos]
            self.pos += 1
            if char == '\n':
                self.line += 1
                self.column = 1
            else:
                self.column += 1
            return char
        return '\0'

    def _skip_whitespace(self):
        """Skip whitespace characters."""
        while self._peek() in (' ', '\t', '\n', '\r'):
            self._advance()

    def _skip_comment(self):
        """Skip single-line comment."""
        while self._peek() != '\n' and self._peek() != '\0':
            self._advance()

    def _read_identifier(self):
        """Read identifier or keyword."""
        start_pos = self.pos
        start_col = self.column

        # Support Unicode symbols like Ω
        while self._peek().isalnum() or self._peek() in ('_', 'Ω'):
            self._advance()

        value = self.source[start_pos:self.pos]
        token_type = self.KEYWORDS.get(value, TokenType.IDENTIFIER)

        token = Token(token_type, value, self.line, start_col)
        self.tokens.append(token)

    def _read_number(self):
        """Read numeric literal."""
        start_pos = self.pos
        start_col = self.column

        # Support scientific notation
        while self._peek().isdigit() or self._peek() in ('.', 'e', 'E', '-', '+'):
            self._advance()

        value_str = self.source[start_pos:self.pos]
        try:
            value = float(value_str) if '.' in value_str or 'e' in value_str.lower() else int(value_str)
        except ValueError:
            raise SyntaxError(f"Invalid number format '{value_str}' at line {self.line}")

        token = Token(TokenType.NUMBER, value, self.line, start_col)
        self.tokens.append(token)

    def _read_string(self):
        """Read string literal."""
        quote_char = self._peek()
        self._advance()  # Skip opening quote

        start_pos = self.pos
        start_col = self.column - 1

        while self._peek() != quote_char and self._peek() != '\0':
            if self._peek() == '\\':
                self._advance()  # Skip escape char
            self._advance()

        if self._peek() == '\0':
            raise SyntaxError(f"Unterminated string at line {self.line}")

        value = self.source[start_pos:self.pos]
        self._advance()  # Skip closing quote

        token = Token(TokenType.STRING, value, self.line, start_col)
        self.tokens.append(token)

    def _add_token(self, token_type: TokenType, value: Any):
        """Add a token to the list."""
        token = Token(token_type, value, self.line, self.column)
        self.tokens.append(token)


# ============================================================================
# II. AST NODES: EVOLUTION Block Structure
# ============================================================================

@dataclass
class ASTNode:
    """Base AST node."""
    line: int


@dataclass
class EvolutionBlock(ASTNode):
    """
    EVOLUTION block AST node.

    Represents the Autopoietic Meta-Optimization configuration:

    EVOLUTION {
        OMEGA {
            objective = maximize(coherence) + minimize(gamma)
            fitness_function = FBC
        }
        GMETA {
            selection = tournament(size=5)
            crossover_rate = 0.7
            mutation_rate = 0.1
        }
        AURA {
            field_coupling = 0.95
            coherence_target = 0.90
            phi_threshold = 0.75
        }
    }
    """
    omega_config: Dict[str, Any]      # AΩ objective configuration
    gmeta_config: Dict[str, Any]      # GMeta selection engine config
    aura_config: Dict[str, Any]       # Aura field optimization config

    def __repr__(self):
        return f"EvolutionBlock(omega={self.omega_config}, gmeta={self.gmeta_config}, aura={self.aura_config})"


@dataclass
class OrganismNode(ASTNode):
    """Enhanced Organism node with EVOLUTION support."""
    name: str
    dna_block: Optional[Any]
    genome_block: Optional[Any]
    quantum_block: Optional[Any]
    evolution_block: Optional[EvolutionBlock]  # New: AΩ integration


@dataclass
class OmegaConfig(ASTNode):
    """AΩ objective function configuration."""
    objective_expr: str              # e.g., "maximize(coherence) + minimize(gamma)"
    fitness_function: str            # e.g., "FBC" (Bi-Conjugate Field)
    optimization_target: str         # e.g., "quantum_darwinism"


@dataclass
class GMetaConfig(ASTNode):
    """GMeta Selection Engine configuration."""
    selection_method: str            # tournament, roulette, rank, etc.
    selection_params: Dict[str, Any] # e.g., {"size": 5}
    crossover_rate: float            # 0.0 - 1.0
    mutation_rate: float             # 0.0 - 1.0
    elitism: bool                    # Preserve best organisms


@dataclass
class AuraConfig(ASTNode):
    """Aura field optimization configuration."""
    field_coupling: float            # Quantum field coupling strength (0.0 - 1.0)
    coherence_target: float          # Target coherence level
    decoherence_limit: float         # Maximum allowed Γ
    phi_threshold: float             # Φ (consciousness) emergence threshold
    lambda_phi_constant: float       # ΛΦ universal constant (default: 2.176435e-8)


# ============================================================================
# III. PARSER ENHANCEMENT: EVOLUTION Block Parsing
# ============================================================================

class AuraParser:
    """
    Enhanced DNA-Lang Parser with EVOLUTION block support.

    Grammar Extension:

    organism := ORGANISM identifier LBRACE
                    dna_block?
                    genome_block?
                    quantum_block?
                    evolution_block?    # NEW
                RBRACE

    evolution_block := EVOLUTION LBRACE
                           omega_block
                           gmeta_block
                           aura_block
                       RBRACE

    omega_block := OMEGA LBRACE
                       (identifier EQUALS expression)+
                   RBRACE

    gmeta_block := GMETA LBRACE
                       (identifier EQUALS expression)+
                   RBRACE

    aura_block := AURA LBRACE
                      (identifier EQUALS expression)+
                  RBRACE
    """

    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0

    def parse(self) -> OrganismNode:
        """Parse the token stream into an AST."""
        return self._parse_organism()

    def _current(self) -> Token:
        """Get current token."""
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return self.tokens[-1]  # EOF

    def _peek(self, offset: int = 0) -> Token:
        """Peek at token at current position + offset."""
        pos = self.pos + offset
        if pos < len(self.tokens):
            return self.tokens[pos]
        return self.tokens[-1]

    def _advance(self) -> Token:
        """Advance to next token."""
        token = self._current()
        if self.pos < len(self.tokens) - 1:
            self.pos += 1
        return token

    def _expect(self, token_type: TokenType) -> Token:
        """Expect a specific token type."""
        token = self._current()
        if token.type != token_type:
            raise SyntaxError(
                f"Expected {token_type}, got {token.type} at line {token.line}, column {token.column}"
            )
        return self._advance()

    def _parse_organism(self) -> OrganismNode:
        """Parse ORGANISM block with optional EVOLUTION."""
        organism_token = self._expect(TokenType.ORGANISM)
        name_token = self._expect(TokenType.IDENTIFIER)
        self._expect(TokenType.LBRACE)

        dna_block = None
        genome_block = None
        quantum_block = None
        evolution_block = None

        # Parse blocks (order-independent)
        while self._current().type != TokenType.RBRACE:
            if self._current().type == TokenType.DNA:
                dna_block = self._parse_dna_block()
            elif self._current().type == TokenType.GENOME:
                genome_block = self._parse_genome_block()
            elif self._current().type == TokenType.QUANTUM:
                quantum_block = self._parse_quantum_block()
            elif self._current().type == TokenType.EVOLUTION:
                evolution_block = self._parse_evolution_block()
            else:
                raise SyntaxError(
                    f"Unexpected token {self._current().type} in ORGANISM at line {self._current().line}"
                )

        self._expect(TokenType.RBRACE)

        return OrganismNode(
            name=name_token.value,
            dna_block=dna_block,
            genome_block=genome_block,
            quantum_block=quantum_block,
            evolution_block=evolution_block,
            line=organism_token.line
        )

    def _parse_evolution_block(self) -> EvolutionBlock:
        """
        Parse EVOLUTION block.

        EVOLUTION {
            OMEGA { ... }
            GMETA { ... }
            AURA { ... }
        }
        """
        evolution_token = self._expect(TokenType.EVOLUTION)
        self._expect(TokenType.LBRACE)

        omega_config = None
        gmeta_config = None
        aura_config = None

        while self._current().type != TokenType.RBRACE:
            if self._current().type == TokenType.OMEGA:
                omega_config = self._parse_omega_block()
            elif self._current().type == TokenType.GMETA:
                gmeta_config = self._parse_gmeta_block()
            elif self._current().type == TokenType.AURA:
                aura_config = self._parse_aura_block()
            else:
                raise SyntaxError(
                    f"Unexpected token {self._current().type} in EVOLUTION at line {self._current().line}"
                )

        self._expect(TokenType.RBRACE)

        if not all([omega_config, gmeta_config, aura_config]):
            raise SyntaxError(
                f"EVOLUTION block must contain OMEGA, GMETA, and AURA sub-blocks at line {evolution_token.line}"
            )

        return EvolutionBlock(
            omega_config=omega_config,
            gmeta_config=gmeta_config,
            aura_config=aura_config,
            line=evolution_token.line
        )

    def _parse_omega_block(self) -> Dict[str, Any]:
        """Parse OMEGA (AΩ) objective configuration."""
        self._expect(TokenType.OMEGA)
        self._expect(TokenType.LBRACE)

        config = {}
        while self._current().type != TokenType.RBRACE:
            key = self._expect(TokenType.IDENTIFIER).value
            self._expect(TokenType.EQUALS)
            value = self._parse_expression()
            config[key] = value

        self._expect(TokenType.RBRACE)
        return config

    def _parse_gmeta_block(self) -> Dict[str, Any]:
        """Parse GMETA Selection Engine configuration."""
        self._expect(TokenType.GMETA)
        self._expect(TokenType.LBRACE)

        config = {}
        while self._current().type != TokenType.RBRACE:
            key = self._expect(TokenType.IDENTIFIER).value
            self._expect(TokenType.EQUALS)
            value = self._parse_expression()
            config[key] = value

        self._expect(TokenType.RBRACE)
        return config

    def _parse_aura_block(self) -> Dict[str, Any]:
        """Parse AURA field optimization configuration."""
        self._expect(TokenType.AURA)
        self._expect(TokenType.LBRACE)

        config = {}
        while self._current().type != TokenType.RBRACE:
            key = self._expect(TokenType.IDENTIFIER).value
            self._expect(TokenType.EQUALS)
            value = self._parse_expression()
            config[key] = value

        self._expect(TokenType.RBRACE)
        return config

    def _parse_expression(self) -> Any:
        """Parse simple expression (simplified for reference)."""
        token = self._current()

        if token.type == TokenType.NUMBER:
            self._advance()
            return token.value
        elif token.type == TokenType.STRING:
            self._advance()
            return token.value
        elif token.type == TokenType.IDENTIFIER:
            # Could be function call or identifier
            self._advance()
            if self._current().type == TokenType.LPAREN:
                # Function call
                return self._parse_function_call(token.value)
            return token.value
        else:
            raise SyntaxError(f"Unexpected token in expression: {token.type} at line {token.line}")

    def _parse_function_call(self, name: str) -> str:
        """Parse function call (simplified)."""
        self._expect(TokenType.LPAREN)
        args = []

        while self._current().type != TokenType.RPAREN:
            args.append(self._parse_expression())
            if self._current().type == TokenType.COMMA:
                self._advance()

        self._expect(TokenType.RPAREN)
        return f"{name}({', '.join(str(arg) for arg in args)})"

    def _parse_dna_block(self) -> Dict[str, Any]:
        """Parse DNA block (stub for reference)."""
        self._expect(TokenType.DNA)
        self._expect(TokenType.LBRACE)
        # ... implementation details ...
        while self._current().type != TokenType.RBRACE:
            self._advance()
        self._expect(TokenType.RBRACE)
        return {}

    def _parse_genome_block(self) -> Dict[str, Any]:
        """Parse GENOME block (stub for reference)."""
        self._expect(TokenType.GENOME)
        self._expect(TokenType.LBRACE)
        # ... implementation details ...
        while self._current().type != TokenType.RBRACE:
            self._advance()
        self._expect(TokenType.RBRACE)
        return {}

    def _parse_quantum_block(self) -> Dict[str, Any]:
        """Parse QUANTUM block (stub for reference)."""
        self._expect(TokenType.QUANTUM)
        self._expect(TokenType.LBRACE)
        # ... implementation details ...
        while self._current().type != TokenType.RBRACE:
            self._advance()
        self._expect(TokenType.RBRACE)
        return {}


# ============================================================================
# EXAMPLE: DNA-Lang Organism with EVOLUTION Block
# ============================================================================

EXAMPLE_ORGANISM_WITH_EVOLUTION = """
ORGANISM QuantumDarwinThreatDetector {
    DNA {
        author = "Jeremy Green & Devin Phillip Davis"
        version = "2.0.0-aura"
        target = "ibm_kyoto"
    }

    GENOME {
        GENE GammaMonitor {
            TRAITS {
                sensor_resolution = 1024
                gamma_threshold = 0.60
            }
        }

        GENE ThreatClassifier {
            TRAITS {
                threat_categories = "HNDL,SideChannel,Backdoor,FaultInjection"
                confidence_threshold = 0.85
            }
        }
    }

    QUANTUM {
        backend = "ibm_kyoto"
        shots = 1000
        optimization_level = 3
    }

    EVOLUTION {
        OMEGA {
            objective = "maximize(coherence) + minimize(gamma) + maximize(phi)"
            fitness_function = "FBC"
            optimization_target = "quantum_darwinism"
        }

        GMETA {
            selection = "tournament"
            tournament_size = 5
            crossover_rate = 0.7
            mutation_rate = 0.1
            elitism = true
            elite_count = 2
        }

        AURA {
            field_coupling = 0.95
            coherence_target = 0.90
            decoherence_limit = 0.15
            phi_threshold = 0.75
            lambda_phi_constant = 2.176435e-8
        }
    }
}
"""


# ============================================================================
# Demo: Lexing and Parsing with EVOLUTION Support
# ============================================================================

def demo_lexer_parser():
    """Demonstrate EVOLUTION block lexing and parsing."""
    print("=" * 80)
    print("DNA-Lang Aura Enhancement: EVOLUTION Block Demo")
    print("=" * 80)

    # Tokenize
    print("\n[1] TOKENIZATION")
    print("-" * 80)
    lexer = AuraLexer(EXAMPLE_ORGANISM_WITH_EVOLUTION)
    tokens = lexer.tokenize()

    # Show EVOLUTION-related tokens
    evolution_tokens = [t for t in tokens if 'EVOLUTION' in str(t.type) or
                        t.type in (TokenType.OMEGA, TokenType.GMETA, TokenType.AURA, TokenType.FBC)]

    print(f"Total tokens: {len(tokens)}")
    print(f"EVOLUTION-related tokens: {len(evolution_tokens)}")
    for token in evolution_tokens[:10]:  # Show first 10
        print(f"  {token.type:<20} | {token.value!r:<30} | Line {token.line}")

    # Parse
    print("\n[2] PARSING")
    print("-" * 80)
    parser = AuraParser(tokens)
    ast = parser.parse()

    print(f"Organism Name: {ast.name}")
    print(f"Has EVOLUTION block: {ast.evolution_block is not None}")

    if ast.evolution_block:
        print("\n[3] EVOLUTION BLOCK STRUCTURE")
        print("-" * 80)

        print("\nΩ (OMEGA) Configuration:")
        for key, value in ast.evolution_block.omega_config.items():
            print(f"  {key}: {value}")

        print("\nGMeta Selection Engine:")
        for key, value in ast.evolution_block.gmeta_config.items():
            print(f"  {key}: {value}")

        print("\nAURA Field Optimization:")
        for key, value in ast.evolution_block.aura_config.items():
            print(f"  {key}: {value}")

    print("\n" + "=" * 80)
    print("EVOLUTION block successfully parsed!")
    print("=" * 80)


if __name__ == "__main__":
    demo_lexer_parser()
