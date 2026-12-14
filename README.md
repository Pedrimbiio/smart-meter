# Smart Meter

Starter project that simulates electricity meter readings, stores them in SQLite
and estimates cost. Needs Python 3.8+ and no extra packages.

```bash
python -m smart_meter --count 60 --rate 25   # use your own price per kWh
python -m unittest
```

Readings are simulated, not measured. Cost is a flat rate with no taxes or fees.
