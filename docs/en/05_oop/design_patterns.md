# Choosing a design pattern

“What changes when Iryna adds a bicycle courier?” asks Maksym. Anna lists the delivery price, the checkout screen and the member discount. Only the delivery price needs a new rule.

## Start at the receipt

A member buys goods worth 200 and pays 30 for delivery. A 10% discount on goods produces 210. Applying it to everything produces 207. Decide which receipt is correct before naming a pattern.

| Question | Design to try | Smallest useful test |
| --- | --- | --- |
| Which price rule applies? | [Strategy](patterns/pattern_03_strategy.md) | Same basket, two rules |
| Can two decisions vary independently? | [Composition](patterns/pattern_03_composition.md) | Two discounts crossed with two delivery modes |
| Must every quote run the same checks? | [Template method](patterns/pattern_01_template_method.md) | Negative distance in every implementation |
| Who can reject a repeated action? | [State machine](patterns/pattern_01_state_machine.md) | Collect twice |
| How can a test avoid an external provider? | [Dependency injection](patterns/pattern_01_dependency_injection.md) | Record one outgoing request |

## Decide when to stop

For a single fixed fee, write a function and a test. Add another abstraction when you can name the second behaviour or the rule it protects. Ask a classmate to add bicycle delivery. Which existing files did they need to edit?

[Browse the worked examples](patterns/index.md)
