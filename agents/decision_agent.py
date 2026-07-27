"""
EngineAI - Decision Agent
Version: 1.2
"""

from agents.technical_agent import TechnicalResult


class DecisionAgent:

    def decide(self, technical: TechnicalResult) -> dict:

        return {
            "signal": technical.signal,
            "score": technical.score,
            "confidence": technical.confidence,
            "reasons": technical.reasons
        }