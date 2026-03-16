# dataforge
Generate realistic test data: users, orders, logs.
```bash
python dataforge.py users -n 100 -f csv -o users.csv
python dataforge.py orders -n 50 --seed 42
python dataforge.py logs -n 1000 -f jsonl -o app.log
```
## Zero dependencies. Python 3.6+.
