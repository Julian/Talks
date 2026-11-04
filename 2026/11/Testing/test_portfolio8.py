from portfolio4 import Portfolio

import pytest

def test_buy_one_stock():
    p = Portfolio()
    p.buy("IBM", 100, 176.48)
    assert p.cost() == 17648.0

def test_buy_two_stocks():
    p = Portfolio()
    p.buy("IBM", 100, 176.48)
    p.buy("HPQ", 100, 36.15)
    assert p.cost() == 21263.0

def test_empty():
    p = Portfolio()
    assert p.cost() == 0

def test_missing_price():
  p = Portfolio()
  with pytest.raises(TypeError):
    p.buy("AAPL", 100)

@pytest.fixture
def msft_dell_orcl():
    p = Portfolio()
    p.buy("MSFT", 100, 27.0)
    p.buy("DELL", 100, 17.0)
    p.buy("ORCL", 100, 34.0)
    return p

def test_sell(msft_dell_orcl):
    msft_dell_orcl.sell("MSFT", 50)
    assert msft_dell_orcl.cost() == 6450

def test_not_enough_owned(msft_dell_orcl):
    with pytest.raises(ValueError):
        msft_dell_orcl.sell("MSFT", 200)

def test_not_owned(msft_dell_orcl):
    with pytest.raises(ValueError):
        msft_dell_orcl.sell("IBM", 1)

def test_sell_after_separate_buys():
    p = Portfolio()
    p.buy("MSFT", 50, 27.0)
    p.buy("MSFT", 50, 37.0)
    p.sell("MSFT", 75)

def test_value():
    def fake_current_prices(_):
        return {"MSFT": 50, "AAPL": 100}

    p = Portfolio(current_prices=fake_current_prices)
    p.buy("MSFT", 100, 27.0)
    p.buy("AAPL", 100, 20)

    assert p.value() == 100 * 50 + 100 * 100
