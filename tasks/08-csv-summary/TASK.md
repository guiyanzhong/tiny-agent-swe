Write `summary.json` for `data/orders.csv` with exactly this shape:

    {"rows": <number of data rows>,
     "total": <sum of amount>,
     "by_region": {<region>: <sum of amount>, ...}}

`by_region` keys must be sorted alphabetically. All numbers are integers.
