import httpx

def current_prices(symbols) -> dict[str, float]:
    """Return a mapping of the given symbols to their current price."""
    response = httpx.get(
        "https://www.alphavantage.co/query",
        params=[
            ("function", "REALTIME_BULK_QUOTES"),
            ("symbol", ",".join(symbols)),
            ("apikey", "demo"),
        ],
    )
    quotes = response.json()["data"]
    return {each["symbol"]: float(each["close"]) for each in quotes}


class Portfolio:
    """A simple stock portfolio."""
    def __init__(self, current_prices=current_prices):
        # name, shares and price for all of the stocks we own
        self.owned: list[list] = []
        self.current_prices = current_prices

    def buy(self, name: str, shares: int, price: float):
        """Buy some new shares of a stock."""
        self.owned.append([name, shares, price])

    def cost(self) -> float:
        """What's the total cost of this portfolio?"""
        return sum(
            shares * price
            for _, shares, price in self.owned
        )

    def sell(self, name: str, shares: int):
        """Sell some shares of an owned stock."""
        holdings = []
        total = 0
        for holding in self.owned:
            if holding[0] != name:
                continue
            if holding[1] > shares:
                holding[1] -= shares
                return
            holdings.append(holding)
            total += holding[1]

        if total < shares:
            raise ValueError(f"Not enough shares owned of {name}")

    def value(self):
        """The current value of the portfolio."""
        symbols = set(symbol for symbol, _, _ in self.owned)
        prices = self.current_prices(symbols)
        return sum(
            shares * prices[symbol]
            for symbol, shares, _ in self.owned
        )
