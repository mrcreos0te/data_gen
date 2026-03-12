"""Operations package — exports every concrete Operation subclass."""

from operations.tier1 import (
    BasicAddition,
    BasicSubtraction,
    BasicMultiplication,
    BasicDivision,
    SimpleComparison,
)
from operations.tier2 import (
    MultiOpArithmetic,
    PercentageCalc,
    FractionArithmetic,
    TimeArithmetic,
    RatioProportion,
    GCDAndLCM,
    ExponentiationRoots,
    TaskEstimation,
)
from operations.tier3 import (
    MultiStepWordProblem,
    AlgebraicReasoning,
    SequenceCompletion,
    CompoundPercentage,
    Combinatorics,
    SimpleProbability,
    EstimationChain,
    GeometricCalc,
)

TIER1_CLASSES = [
    BasicAddition,
    BasicSubtraction,
    BasicMultiplication,
    BasicDivision,
    SimpleComparison,
]

TIER2_CLASSES = [
    MultiOpArithmetic,
    PercentageCalc,
    FractionArithmetic,
    TimeArithmetic,
    RatioProportion,
    GCDAndLCM,
    ExponentiationRoots,
]

TIER3_CLASSES = [
    MultiStepWordProblem,
    AlgebraicReasoning,
    SequenceCompletion,
    CompoundPercentage,
    Combinatorics,
    SimpleProbability,
    EstimationChain,
    GeometricCalc,
]

ALL_CLASSES = TIER1_CLASSES + TIER2_CLASSES + TIER3_CLASSES

__all__ = [
    "BasicAddition", "BasicSubtraction", "BasicMultiplication",
    "BasicDivision", "SimpleComparison",
    "MultiOpArithmetic", "PercentageCalc", "FractionArithmetic",
    "TimeArithmetic", "RatioProportion", "GCDAndLCM", "ExponentiationRoots",
    "MultiStepWordProblem", "AlgebraicReasoning", "SequenceCompletion",
    "CompoundPercentage", "Combinatorics", "SimpleProbability",
    "EstimationChain", "GeometricCalc", "TaskEstimation",
    "TIER1_CLASSES", "TIER2_CLASSES", "TIER3_CLASSES", "ALL_CLASSES",
]
