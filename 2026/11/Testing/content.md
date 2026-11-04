---
title: Testing in Python
location: Columbia University PDL
date: 2026/11/4
author: Julian Berman
---

Hi.
===

<!-- column_layout: [3, 2] -->

<!-- column: 0 -->

![image:width:33%](github.png)

<!-- new_lines: 3 -->

![image:width:25%](githublogo.png)

`/in/julian-berman`

<!-- column: 1 -->

![image](jsonschemalogo.png)
![image](leannvimlogo.png)

<!-- new_lines: 1 -->

---

<!-- new_lines: 1 -->

![image:width:40%](quantumriselogo.png)
![image:width:40%](deloittedigitallogo.png)
![image:width:40%](postmanlogo.png)

<!-- end_slide -->

<!-- jump_to_middle -->

Goals
=====

* Understand why testing is valuable
* Learn how to write and run them
* Experience trying to design a set of tests for a program

<!-- end_slide -->
<!-- jump_to_middle -->

# A Scenario

<!-- column_layout: [1, 5, 5, 1] -->
<!-- incremental_lists: true -->

<!-- column: 1 -->

* You write code to solve a problem you have.
* It runs and does what you want.
* Great!

<!-- column: 2 -->

* In 6 months you run into an extremely similar situation.
* You just need to modify the program you wrote in a tiny way.
* But you don't remember how it works.
* When you change it you're worried you broke it somehow.
* Now you have to spend time understanding the program you wrote to carefully change it.
* Less great.

<!-- end_slide -->

<!-- jump_to_middle -->

Or worse, you ran the same code and in 6 months it doesn't work.
===

What could possibly have changed???

<!-- end_slide -->

<!-- jump_to_middle -->

Or you have a friend or colleague trying to figure this out!
===

<!-- end_slide -->

<!-- jump_to_middle -->

Testing
======

* Tells you your code works
* Saves you time
* Helps you change your code
* Helps other people work on it
* Can help you figure out how to design your program

<!-- end_slide -->

<!-- jump_to_middle -->

It's hard!
======

* Extra work
* Needs motivation
* Needs to become part of a routine
* But it's worth it

<!-- end_slide -->

<!-- jump_to_middle -->

And With AI...
======

* Even more important
* Means for precise specification
* Means for even more refactoring!

<!-- end_slide -->

<!-- jump_to_middle -->

Outline
======

* Growing tests
* `py.test`
* Practice

<!-- end_slide -->


```file {all|3-5|7-9|10-16} +line_numbers
path: portfolio.py
language: python
```

<!-- end_slide -->

<!-- jump_to_middle -->

How do we know it works?
========================

<!-- end_slide -->

# First test: interactive

```python +exec:uv
/// from portfolio import Portfolio
p = Portfolio()
/// print(
p.cost()
/// )
```

<!-- pause -->

```python +exec:uv
/// from portfolio import Portfolio
/// p = Portfolio()
p.buy("IBM", 100, 176.48)
/// print(
p.cost()
/// )
```

<!-- pause -->

```python +exec:uv
/// from portfolio import Portfolio
/// p = Portfolio()
/// p.buy("IBM", 100, 176.48)
p.buy("HPQ", 100, 36.15)
/// print(
p.cost()
/// )
```

<!-- pause -->

✅ Good: testing the code

❌ Bad: not repeatable

❌ Bad: labor intensive

❌ Bad: is it right?

<!-- end_slide -->

# Second test: standalone

```file
path: portfolio_test1.py
language: python
```

```sh +exec
python portfolio_test1.py
```

<!-- pause -->

✅ Good: testing the code

✅ Better: repeatable

✅ Better: low effort

❌ Bad: is it right?

<!-- end_slide -->

# Third test: expected results

```file
path: portfolio_test2.py
language: python
```

```sh +exec
python portfolio_test2.py
```

<!-- pause -->

✅ Good: repeatable & low effort

✅ Better: explicit expected results

❌ Bad: we have to check them ourselves

<!-- end_slide -->
<!-- jump_to_middle -->

# Aside: `assert`

```python +exec:uv
assert 12 > 4
```

<!-- end_slide -->
<!-- jump_to_middle -->

```python +exec:uv
assert int("37") == 37
```

<!-- end_slide -->
<!-- jump_to_middle -->

```python +exec:uv
assert list("abc") == ["x", "y", "z"]
```

<!-- end_slide -->

# Fourth test: check results automatically

```file
path: portfolio_test3.py
language: python
```

<!-- pause -->

✅ Good: repeatable & low effort

✅ Good: explicit expected results

✅ Good: results checked automatically

<!-- end_slide -->

# Fourth test: how does failure look?

```sh +exec
python portfolio_test3_broken.py
```

<!-- pause -->

✅ Good: repeatable & low effort

✅ Good: results checked automatically

✅ OK: visible failures, though cluttered

❌ Bad: failure stops tests

<!-- end_slide -->

<!-- jump_to_middle -->
<!-- incremental_lists: true -->

Getting complicated!
===================

* Tests will grow
* Now our tests start to seem like a program themselves!
* They'll need engineering!
* But this seems like a common problem
* Usually that means someone will have solved it!
* Handle these issues in standard ways.

<!-- end_slide -->
<!-- jump_to_middle -->

Good tests
=========

* Easy to run
* Automated
* Fast
* Reliable
* Informative
* Focused


<!-- end_slide -->
<!-- jump_to_middle -->

py.test
=======

testing framework

<!-- end_slide -->
<!-- jump_to_middle -->

# py.test

* most popular testing project
* open source
* widely used for all kinds of projects
* attempt to simplify the `unittest` standard library module

<!-- end_slide -->

# A simple test file

```file
path: test_portfolio1.py
language: python
```

```sh +exec
uvx pytest test_portfolio1.py
```

<!-- end_slide -->
<!-- jump_to_middle -->

# Conceptually...

```python
# What py.test is doing for us is as if we wrote:
try:
  test_buy_one_stock()
except AssertionError:
  [record failure]
else:
  [record success]
```

<!-- end_slide -->

# More Tests

```file
path: test_portfolio2.py
language: python
```

```sh +exec
uvx pytest test_portfolio2.py
```

<!-- end_slide -->

# Conceptually...

```python
# What py.test is doing for us is as if we wrote:
try:
  test_buy_one_stock()
except AssertionError:
  [record failure]
else:
  [record success]

try:
  test_buy_two_stocks()
except AssertionError:
  [record failure]
else:
  [record success]

try:
  test_empty()
except AssertionError:
  [record failure]
else:
  [record success]
```

<!-- end_slide -->
<!-- jump_to_middle -->

# Test Isolation

* each test is in its own function
* tests don't affect each other
* failure doesn't stop the next tests

<!-- end_slide -->

# How does failure look?

```sh +exec
uvx pytest test_portfolio2_broken.py
```

<!-- end_slide -->

# Remember: Tests Are Code!

```python
def portfolio_with(stocks):
  p = Portfolio()
  for name, shares, price in stocks:
    p.buy(name, shares, price)
  return p

def test_buy_one_stock():
    p = portfolio_with([("IBM", 100, 176.48)])
    assert p.cost() == 17648.0

def test_buy_two_stocks():
    p = portfolio_with([
      ("IBM", 100, 176.48),
      ("HPQ", 100, 36.15),
    ])
    assert p.cost() == 21263.0

def test_empty():
    p = Portfolio()
    assert p.cost() == 0
```

<!-- end_slide -->
<!-- jump_to_middle -->

And they can teach you things about your code itself!
===

<!-- end_slide -->

# Third possible outcome (kind of!)

```sh +exec
uvx pytest test_portfolio2_broken2.py
```

<!-- end_slide -->

# Negative Tests

```python
def test_missing_price():
  p = Portfolio()
  p.buy("AAPL", 100)
```

```sh +exec
uvx pytest test_portfolio3_broken.py
```

<!-- end_slide -->

# Negative Tests

```python
import pytest

def test_missing_price():
  p = Portfolio()
  with pytest.raises(TypeError):
    p.buy("AAPL", 100)
```

```sh +exec
uvx pytest test_portfolio3.py
```

<!-- end_slide -->

# `Portfolio.sell`

```python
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
```

<!-- end_slide -->

```python
def test_sell():
    p = Portfolio()
    p.buy("MSFT", 100, 27.0)
    p.buy("DELL", 100, 17.0)
    p.buy("ORCL", 100, 34.0)
    p.sell("MSFT", 50)
    assert p.cost() == 6450

def test_not_enough_owned():
    p = Portfolio()  # didn't we just do this?
    p.buy("MSFT", 100, 27.0)
    p.buy("DELL", 100, 17.0)
    p.buy("ORCL", 100, 34.0)
    with pytest.raises(ValueError):
        p.sell("MSFT", 200)

def test_not_owned():
    p = Portfolio()  # and again??
    p.buy("MSFT", 100, 27.0)
    p.buy("DELL", 100, 17.0)
    p.buy("ORCL", 100, 34.0)
    with pytest.raises(ValueError):
        p.sell("IBM", 1)
```

```sh +exec
uvx pytest test_portfolio4.py
```

<!-- end_slide -->


```python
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
```

```sh +exec
uvx pytest test_portfolio5.py
```

<!-- end_slide -->
<!-- jump_to_middle -->

Fixtures
========

* Reusable, shareable context for tests
* Keep the tests *isolated* while still letting us reuse common code!

<!-- end_slide -->
<!-- jump_to_middle -->

Tests for Test Helpers
========

Don't be afraid if you realize your test helpers (fixtures) might themselves need tests!

<!-- end_slide -->
<!-- jump_to_middle -->

```python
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
```

Is this code right?

<!-- end_slide -->

```python
def test_sell_after_separate_buys():
    p = Portfolio()
    p.buy("MSFT", 50, 27.0)
    p.buy("MSFT", 50, 37.0)
    p.sell("MSFT", 75)
```

```sh +exec
uvx pytest test_portfolio6.py
```

<!-- end_slide -->
<!-- jump_to_middle -->

```python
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
```

Is this code right?

<!-- pause -->

(Still no!)

<!-- end_slide -->
<!-- jump_to_middle -->

Have tests != bug-free!
===

Your tests and code are as solid as you made them!

<!-- end_slide -->
<!-- jump_to_middle -->

Real programs are tricky.
===

<!-- end_slide -->
<!-- jump_to_middle -->

# Interdependencies

* We like to design programs to have layers
* Lots of functions and objects working together
* They depend on each other
* This makes testing one piece at a time hard

<!-- end_slide -->
<!-- jump_to_middle -->

# So what?

* Bad because it means more code runs in each of your tests
* That means when a test fails you need to eliminate lots of possibilities for why it fails
* Makes tests slow, unpredictable or both

<!-- end_slide -->

```python
    def current_prices(self) -> dict[str, float]:
        """Return a mapping of each owned stock to its current price."""
        symbols = set(symbol for symbol, _, _ in self.owned)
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

    def value(self):
        """The current value of the portfolio."""
        prices = self.current_prices()
        return sum(
            shares * prices[symbol]
            for symbol, shares, _ in self.owned
        )
```

<!-- pause -->

```python +exec:uv
/// from portfolio3 import Portfolio
p = Portfolio()
p.buy("MSFT", 100, 137.12)
p.buy("AAPL", 50, 237.73)
p.buy("IBM", 50, 37.37)
/// print(
p.current_prices()
/// )
```

<!-- pause -->

```python +exec:uv
/// from portfolio3 import Portfolio
/// p = Portfolio()
/// p.buy("MSFT", 100, 137.12)
/// p.buy("AAPL", 50, 237.73)
/// p.buy("IBM", 50, 37.37)
/// print(
p.value()
/// )
```

<!-- end_slide -->
<!-- jump_to_middle -->

# But does it work??

* Live data: unpredictable
* Slow?
* What if the site is down?

<!-- end_slide -->
<!-- jump_to_middle -->

Realize
===

*Assuming* the API is up and working, does my code work?

<!-- end_slide -->
<!-- jump_to_middle -->

# Wouldn't it be nice if...

```python
def fake_current_prices(symbols: list[str]):
  return {"MSFT": 100, "AAPL": 200}
```

<!-- end_slide -->

```python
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
        self.owned: list[list[str, int, float]] = []
        self.current_prices = current_prices

    ...

    def value(self):
        """The current value of the portfolio."""
        symbols = set(symbol for symbol, _, _ in self.owned)
        prices = self.current_prices(symbols)
        return sum(
            shares * prices[symbol]
            for symbol, shares, _ in self.owned
        )
```

<!-- end_slide -->

```python
def test_value():
    def fake_current_prices(_):
        return {"MSFT": 50, "AAPL": 100}

    p = Portfolio(current_prices=fake_current_prices)
    p.buy("MSFT", 100, 27.0)
    p.buy("AAPL", 100, 20)

    assert p.value() == 100 * 50 + 100 * 100
```

```sh +exec
uvx pytest test_portfolio8.py
```
<!-- pause -->

✅ Great: reliable result

✅ Great: fast

✅ Great: doesn't use the internet

✅ Great: tests our code, not the API

<!-- end_slide -->
<!-- jump_to_middle -->

Realize
===

It's ok -- and good -- that sometimes your tests will force or encourage you to change your program!

<!-- end_slide -->
<!-- jump_to_middle -->

# What We Didn't Have Time For: Tools

* `pytest.mark.parametrize`
* `sphinx.ext.doctest`
* `unittest`
* `coverage`
* `selenium` / `playwright`
* GitHub Actions + CI

<!-- end_slide -->
<!-- jump_to_middle -->

# What We Didn't Have Time For: Topics

* TDD
* BDD
* integration tests
* lots more!

<!-- end_slide -->
<!-- jump_to_middle -->

# Testing is...

* complicated
* hard
* worthwhile
* important

<!-- end_slide -->
<!-- jump_to_middle -->

Exercise
===

<!-- end_slide -->

Further References
===

<!-- jump_to_middle -->

* [Ned Batchelder's Getting Started Testing](https://www.youtube.com/watch?v=FxSsnHeWQBY)
  - provided most of the structure and a large portion of content for this!
* [`py.test`'s Getting Started](https://docs.pytest.org/en/stable/getting-started.html)

<!-- new_line -->

* [Anthony Sottile](https://www.youtube.com/@anthonywritescode/search?query=python)

<!-- end_slide -->

<!-- jump_to_middle -->

Thanks!
===

<!-- column_layout: [1, 3, 1] -->
<!-- column: 1 -->

Questions?
