from agents.technical_agent import TechnicalAgent


def main():
    print("=" * 35)
    print("        EngineAI v1.2")
    print("     Think. Analyze. Decide.")
    print("=" * 35)

    from data.market_loader import MarketLoader

    loader = MarketLoader()
    market_data = loader.load_sample_data()

    agent = TechnicalAgent()
    result = agent.analyze(market_data)

    print(f"\nSignal      : {result.signal}")
    print(f"Score       : {result.score}")
    print(f"Confidence  : {result.confidence}%")

    print("\nReasons:")
    for reason in result.reasons:
        print(f"- {reason}")


if __name__ == "__main__":
    main()