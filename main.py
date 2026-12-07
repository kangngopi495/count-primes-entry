import os
from bisect import bisect_left
from itertools import compress
from math import isqrt

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    names = os.listdir(INPUT_DIR)
    in_name = names[0]
    in_path = os.path.join(INPUT_DIR, in_name)
    stem = in_name[:-3] if in_name.endswith(".in") else os.path.splitext(in_name)[0]
    out_path = os.path.join(OUTPUT_DIR, stem + ".out")

    with open(in_path, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    if not nums:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(out_path, "wb") as f:
            pass
        return

    top = max(nums)
    if top <= 2:
        primes = []
    else:
        limit = top - 1
        # Odd-only sieve: index i stands for the odd number 2*i + 1.
        half = (limit + 1) // 2
        sieve = bytearray(b"\x01") * half
        sieve[0] = 0  # 1 is not prime
        root = isqrt(limit)
        zero = b"\x00"
        for p in range(3, root + 1, 2):
            if sieve[p // 2]:
                start = p * p // 2
                sieve[start::p] = zero * ((half - 1 - start) // p + 1)
        primes = [2]
        primes.extend(compress(range(1, limit + 1, 2), sieve))

    out = "\n".join(str(bisect_left(primes, n)) for n in nums)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(out)
        if out:
            f.write("\n")


if __name__ == "__main__":
    main()
