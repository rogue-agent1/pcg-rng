#!/usr/bin/env python3
"""PCG (Permuted Congruential Generator) — fast, small, high-quality."""
import sys

class PCG32:
    def __init__(self, seed=42, seq=54):
        self.state = 0; self.inc = (seq << 1) | 1
        self.next(); self.state += seed; self.next()
    def next(self):
        old = self.state
        self.state = (old * 6364136223846793005 + self.inc) & ((1 << 64) - 1)
        xorshifted = (((old >> 18) ^ old) >> 27) & 0xFFFFFFFF
        rot = (old >> 59) & 31
        return ((xorshifted >> rot) | (xorshifted << ((-rot) & 31))) & 0xFFFFFFFF
    def random(self): return self.next() / 0xFFFFFFFF
    def randint(self, lo, hi): return lo + self.next() % (hi - lo + 1)
    def shuffle(self, lst):
        for i in range(len(lst)-1, 0, -1):
            j = self.next() % (i+1); lst[i], lst[j] = lst[j], lst[i]

def main():
    rng = PCG32(42)
    print("PCG32 random floats:")
    for _ in range(5): print(f"  {rng.random():.10f}")
    lst = list(range(10)); rng.shuffle(lst)
    print(f"Shuffled: {lst}")

if __name__ == "__main__": main()
