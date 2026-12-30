# Numerical integration

The composite trapezoidal and Simpson's rules in plain Python, with a check that each converges at its theoretical order.

## Method

With step size h = (b − a)/n and points xᵢ = a + ih:

- **Trapezoidal:** h [f(a)/2 + f(x₁) + ··· + f(xₙ₋₁) + f(b)/2]
- **Simpson:** h/3 [f(a) + 4f(x₁) + 2f(x₂) + ··· + 4f(xₙ₋₁) + f(b)], for even n

For smooth functions the errors shrink like h² and h⁴.

## Convergence

Integral of sin(x) from 0 to π, exact value 2:

| Intervals | Trapezoidal error | Order | Simpson error | Order |
|---:|---:|---:|---:|---:|
| 10 | 1.648e-02 | | 1.095e-04 | |
| 20 | 4.114e-03 | 2.00 | 6.784e-06 | 4.01 |
| 40 | 1.028e-03 | 2.00 | 4.231e-07 | 4.00 |

## Run it

Python 3.9 or newer, no other dependencies.

```bash
python integration.py
python integration.py --function sine --a 0 --b 3.141592653589793 --n 20
python -m unittest discover -v
```

`--function` accepts `square`, `sine` or `exp`. `--n` must be even.

The tests check the convergence orders, that Simpson's rule is exact for cubics, reversed and equal limits, invalid interval counts and the command line.

## Limitations

The step size is fixed, with no error estimate or adaptive refinement. The convergence orders assume a smooth function and are lost if it has kinks or singularities.

## License

[Apache 2.0](LICENSE)
