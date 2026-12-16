class Solution:
    def reverseBits(self, n: int) -> int:
        binary = "".join(list(reversed(bin(n)[2:])))
        padded = binary + "0" * (32 - len(binary))
        return int(padded, 2)