"""
EngineAI - Technical Analysis Agent
Version: 1.2
"""

from dataclasses import dataclass


@dataclass
class TechnicalResult:
    signal: str
    score: int
    confidence: int
    reasons: list[str]


class TechnicalAgent:

    def analyze(self, market_data: dict) -> TechnicalResult:
        """
        Analyze market technical data and return a trading signal.
        """

        rsi = market_data.get("rsi", 50)
        macd = market_data.get("macd", "neutral")
        volume_change = market_data.get("volume_change", 0)

        score = 50
        reasons = []

        # RSI Analysis
        if rsi < 30:
            score += 15
            reasons.append("RSI indicates oversold conditions.")
        elif rsi > 70:
            score -= 15
            reasons.append("RSI indicates overbought conditions.")

        # MACD Analysis
        if macd == "bullish":
            score += 20
            reasons.append("Bullish MACD crossover.")
        elif macd == "bearish":
            score -= 20
            reasons.append("Bearish MACD crossover.")

        # Volume Analysis
        if volume_change > 20:
            score += 10
            reasons.append("Trading volume increased.")

        # Limit score
        score = max(0, min(score, 100))

        # Decision
        if score >= 70:
            signal = "BUY"
        elif score <= 30:
            signal = "SELL"
        else:
            signal = "HOLD"

        confidence = score

        return TechnicalResult(
            signal=signal,
            score=score,
            confidence=confidence,
            reasons=reasons
        )