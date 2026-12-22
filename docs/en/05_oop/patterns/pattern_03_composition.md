# Composition — combine delivery and discounts

Iryna offers pickup and courier delivery. Both allow a regular or member price. Will adding a third delivery option require two new subclasses?

## Predict the receipt

“Which part of the price changes if we move the customer three kilometres away?” Maksym asks. Anna holds the goods at 200 UAH. Members pay 90% for goods. The courier charges 10 UAH per kilometre.

| Customer | Pickup | Courier, 3 km |
| --- | ---: | ---: |
| Regular | 200 | 230 |
| Member | 180 | 210 |

Why does the cashier get 207 when applying the discount last? That version discounts the courier’s fee too. Iryna wants the courier to receive the full 30.

## Follow the decision

Start with the receipt. The goods determine the discount. Distance determines the fee. These decisions can change independently. Give each one a small contract and let a delivery quote combine their answers.

```mermaid
flowchart TD
Basket --> Discount
Distance --> Transport
Discount --> Total
Transport --> Total
```

## Run the example

```python
class ComposedDelivery:
    def __init__(self, discount, transport):
        self.discount = discount
        self.transport = transport
    def quote(self, basket, km):
        return self.discount(basket) + self.transport(km)

regular = lambda n: n
member = lambda n: n * 90 // 100
pickup = lambda km: 0
courier = lambda km: 10 * km

prices = [ComposedDelivery(rule, mode).quote(200, 3)
          for rule in (regular, member)
          for mode in (pickup, courier)]
assert prices == [200, 230, 180, 210]
```

## Change one requirement

Add a taxi rule with a starting fee of 30 and a rate of 8 per kilometre. Predict both new totals. Now imagine members also get free delivery. Which decision needs access to more information?

[Template method — share the order of operations](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/pattern_01_template_method/) · [All patterns](https://nikoriak.dev/python-fundamentals/en/05_oop/patterns/)
