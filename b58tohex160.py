# b58tohex160.py
# usage: python3 b58tohex160.py < 1addresses.txt > hashes.hex

import sys
ALPH = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'
def b58decode(s):
    n = 0
    for c in s:
        n = n * 58 + ALPH.index(c)
    raw = n.to_bytes(25, 'big')
    return raw[1:21]        # skip version byte, drop 4-byte checksum
for line in sys.stdin:
    addr = line.strip()
    if not addr:
        continue
    try:
        print(b58decode(addr).hex())
    except ValueError:
        pass                # skip malformed lines