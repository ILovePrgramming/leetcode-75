"""LeetCode #190 — Reverse Bits (Easy) | Bit Manipulation
INTUITION: Extract each bit from right, place from left. 32 iterations.
Time O(1), Space O(1)"""
def reverse_bits(n):
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result
if __name__ == "__main__":
    assert reverse_bits(0b00000010100101000001111010011100) == 964176192
    print("✓ All tests passed")
