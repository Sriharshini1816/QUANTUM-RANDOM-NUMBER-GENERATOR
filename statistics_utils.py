"""Statistical helpers for binary sequences."""
from math import log2

def analyze_bits(bit_string: str) -> dict:
    if not bit_string or any(bit not in "01" for bit in bit_string):
        raise ValueError("Input must be a non-empty string of 0s and 1s.")
    total = len(bit_string)
    zeros = bit_string.count("0")
    ones = bit_string.count("1")
    p0, p1 = zeros / total, ones / total
    entropy = sum(-p * log2(p) for p in (p0, p1) if p > 0)
    return {
        "total": total, "zeros": zeros, "ones": ones,
        "zero_percent": p0 * 100, "one_percent": p1 * 100,
        "entropy": entropy,
    }
