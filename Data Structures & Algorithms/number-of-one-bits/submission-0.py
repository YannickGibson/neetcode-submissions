class Solution:
    def hammingWeight(self, n: int) -> int:
        return sum(["1" == x for x in bin(n)[2:]])