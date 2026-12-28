# btc-passphrases

Educational and proof-of-concept (PoC) code.

## b58tohex160.py

Convert Base58Check-encoded Bitcoin addresses into their 160-bit hash160
values, printed as hex.

### Usage

```sh
python3 b58tohex160.py < 1addresses.txt > hashes.hex
```

Reads one address per line from stdin and writes one 40-character hex string
per line to stdout.

### Input

- One Base58Check Bitcoin address per line (for example, P2PKH addresses
  starting with `1`).
- Empty lines are ignored.
- Malformed lines are skipped silently.

### Output

- The 20-byte (160-bit) payload of each address as lowercase hex, one per
  line, in input order.
- Lines that fail to decode produce no output, so output line numbers may not
  match input line numbers.

### How it works

1. Each address is decoded from Base58 using the Bitcoin alphabet
   `123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz`.
2. The decoded integer is rendered as 25 bytes: 1 version byte + 20-byte
   hash160 + 4-byte checksum.
3. The version byte and checksum are dropped; only the 20-byte hash is
   printed.

### Limitations

- No checksum validation: the 4 checksum bytes are discarded without being
  verified.
- Leading zero bytes are not handled: addresses whose Base58 encoding begins
  with `1` characters (which encode leading zero bytes) will decode
  incorrectly, since the script converts the string to a single integer and
  pads/truncates to exactly 25 bytes.
- Only addresses that decode to 25 bytes work; other formats such as Bech32
  (`bc1...`) are not supported.
- Requires Python 3 (uses `int.to_bytes`).

## Workflow

Build Brainflayer first, then run from the repository root:

```sh
cd brainflayer && make && cd ..

python3 b58tohex160.py < 1addresses.txt > hashes.hex
./brainflayer/hex2blf hashes.hex blf.dat

# Verify that a known hash is present in the filter.
head -1 hashes.hex | ./brainflayer/blfchk blf.dat

# Test passphrases.
./brainflayer/brainflayer -b blf.dat -i quotes.txt
```

Additional variants:

```sh
./brainflayer/brainflayer -b blf.dat -t c:str -i quotes.txt
john --wordlist=quotes.txt --rules --stdout | ./brainflayer/brainflayer -b blf.dat
```

> Note: `brainflayer/hexln` hex-encodes its input text, so it does not convert
> Base58 addresses to hash160. Use `b58tohex160.py` for that step.

## Donations

If you find this project useful, you can support its development with Bitcoin.

```
bc1q6jskxdgjevhs407gw0th2k3tkzg092hsymu72d
```

Scan or tap:

![Bitcoin donation QR code](bc1q6jskxdgjevhs407gw0th2k3tkzg092hsymu72d.png)

## Disclaimer

Educational software, provided as-is with no warranties. Use at your own risk.