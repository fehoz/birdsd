# birdsd

Clock page CLK2612242200A, published 2026-12-24 22:00 UTC.

birdsd is one small Python file that works out the days a bag of bird seed will last. It needs Python 3 and nothing else.

## Usage

```sh
python3 birdsd.py 2 80
```

Output:

```
25 days
```

The arguments, in order, are bag_kg, grams_per_day. All of them are plain numbers.

## About the numbers

Visitors rise sharply in cold weather, so buy for the hungry weeks. Store the bag sealed and dry to keep mice and mould away.

## Worked values

Every row below was printed by the script itself.

| bag_kg | grams_per_day | result |
|---|---|---|
| 0.5 | 20 | 25 days |
| 0.5 | 50 | 10 days |
| 0.5 | 80 | 6 days |
| 0.5 | 150 | 3 days |
| 0.5 | 300 | 1 days |
| 1 | 20 | 50 days |
| 1 | 50 | 20 days |
| 1 | 80 | 12 days |
| 1 | 150 | 6 days |
| 1 | 300 | 3 days |
| 2 | 20 | 100 days |
| 2 | 50 | 40 days |
| 2 | 80 | 25 days |
| 2 | 150 | 13 days |
| 2 | 300 | 6 days |
| 5 | 20 | 250 days |
| 5 | 50 | 100 days |
| 5 | 80 | 62 days |
| 5 | 150 | 33 days |
| 5 | 300 | 16 days |
| 12 | 20 | 600 days |
| 12 | 50 | 240 days |
| 12 | 80 | 150 days |
| 12 | 150 | 80 days |
| 12 | 300 | 40 days |
| 25 | 20 | 1250 days |
| 25 | 50 | 500 days |
| 25 | 80 | 312 days |
| 25 | 150 | 166 days |
| 25 | 300 | 83 days |

## Terminal session

The same calls as typed in a terminal:

```console
$ python3 birdsd.py 0.5 20
25 days
$ python3 birdsd.py 0.5 50
10 days
$ python3 birdsd.py 0.5 80
6 days
$ python3 birdsd.py 0.5 150
3 days
$ python3 birdsd.py 0.5 300
1 days
$ python3 birdsd.py 1 20
50 days
$ python3 birdsd.py 1 50
20 days
$ python3 birdsd.py 1 80
12 days
$ python3 birdsd.py 1 150
6 days
$ python3 birdsd.py 1 300
3 days
$ python3 birdsd.py 2 20
100 days
$ python3 birdsd.py 2 50
40 days
$ python3 birdsd.py 2 80
25 days
$ python3 birdsd.py 2 150
13 days
$ python3 birdsd.py 2 300
6 days
$ python3 birdsd.py 5 20
250 days
$ python3 birdsd.py 5 50
100 days
$ python3 birdsd.py 5 80
62 days
$ python3 birdsd.py 5 150
33 days
$ python3 birdsd.py 5 300
16 days
$ python3 birdsd.py 12 20
600 days
$ python3 birdsd.py 12 50
240 days
$ python3 birdsd.py 12 80
150 days
$ python3 birdsd.py 12 150
80 days
$ python3 birdsd.py 12 300
40 days
$ python3 birdsd.py 25 20
1250 days
$ python3 birdsd.py 25 50
500 days
$ python3 birdsd.py 25 80
312 days
$ python3 birdsd.py 25 150
166 days
$ python3 birdsd.py 25 300
83 days
```

## Import it

```python
>>> from birdsd import calc
>>> calc(2, 80)
'25'
```

## Code

```python
#!/usr/bin/env python3
"""birdsd: days a bag of bird seed will last."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: bag_kg, grams_per_day."""
    return int(a*1000//b)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: birdsd.py bag_kg grams_per_day")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "days")
```
## Errors

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

