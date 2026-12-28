# Numerical integration

Trapezoidal and Simpson's rules in plain Python, compared with exact integrals to show how fast each method converges.

## Convergence

Integral of sin(x) from 0 to π, exact value 2:

| Intervals | Trapezoidal error | Simpson error |
|---:|---:|---:|
| 10 | 1.648e-02 | 1.095e-04 |
| 20 | 4.114e-03 | 6.784e-06 |
| 40 | 1.028e-03 | 4.231e-07 |

Doubling the number of intervals cuts the trapezoidal error by about 4 and the Simpson error by about 16. This matches the theory: the methods are second and fourth order.

## Run it

Python 3.9 or newer, no other dependencies.

```bash
python integration.py
python integration.py --function sine --a 0 --b 3.141592653589793 --n 20
```

| Option | Meaning | Default |
|---|---|---|
| `--function` | `square`, `sine` or `exp` | `square` |
| `--a`, `--b` | Lower and upper limits | 0, 1 |
| `--n` | Number of intervals (even, at least 2) | 10 |

## Method

With step size h = (b − a)/n and points xᵢ = a + ih:

- **Trapezoidal:** h [f(a)/2 + f(x₁) + ··· + f(xₙ₋₁) + f(b)/2]
- **Simpson:** h/3 [f(a) + 4f(x₁) + 2f(x₂) + ··· + 4f(xₙ₋₁) + f(b)]

## Tests

```bash
python -m unittest discover -v
```

The tests cover known integrals, reversed and equal limits, and invalid interval counts.

## License

[Apache 2.0](LICENSE)
