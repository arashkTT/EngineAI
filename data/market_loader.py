class MarketLoader:
    """
    Loads market data.
    For now it returns sample data.
    Later it will load real market data from APIs.
    """

    def load_sample_data(self) -> dict:
        return {
            "rsi": 25,
            "macd": "bullish",
            "volume_change": 35
        }