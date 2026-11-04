class Portfolio:
  """A simple stock portfolio."""
  def __init__(self):
    # name, shares and price for all of the stocks we own
    self.owned: list[list] = []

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
    for holding in self.owned:
      if holding[0] == name:
        if holding[1] < shares:
          raise ValueError(f"Not enough shares owned of {name}")
        holding[1] -= shares
        break
    else:
      raise ValueError(f"You don't own shares in {name}.")
