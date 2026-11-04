class Portfolio:
  """A broken stock portfolio."""
  def __init__(self):
    # name, shares and price for all of the stocks we own
    self.owned: list[tuple[str, int, float]] = []

  def buy(self, name: str, shares: int, price: float):
    """Buy some new shares of a stock."""
    self.owned.append((name, shares, float(int(price))))

  def cost(self) -> float:
    """What's the total cost of this portfolio?"""
    return sum(
      shares * price
      for _, shares, price in self.owned
    )
