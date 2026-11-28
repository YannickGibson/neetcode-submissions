class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []
        x = 0
        while x <= n:
            tmp = x
            ones = 0
            while tmp:
                ones += tmp & 1
                tmp >>= 1
            res.append(ones)
            x += 1

        return res