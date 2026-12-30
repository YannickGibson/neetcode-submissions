class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        lengths = defaultdict()
        res = 0
        for num in nums:
            if num not in lengths:
                # Does it extend from both sides?
                if num - 1 in lengths and num + 1 in lengths:
                    # Merge: remove other left end
                    the_sum = lengths[num - 1] + lengths[num + 1] + 1
                    lengths[num - lengths[num - 1]] = the_sum
                    lengths[num + lengths[num + 1]] = the_sum
                    lengths[num] = the_sum
                # Does it extend from left?
                elif num + 1 in lengths:
                    # Shift left
                    lengths[num] = lengths[num + lengths[num + 1]] + 1
                    lengths[num + lengths[num + 1]] = lengths[num]
                # Does it extend from right?
                elif num - 1 in lengths:
                    lengths[num] = lengths[num - lengths[num - 1]] + 1
                    lengths[num - lengths[num - 1]] = lengths[num]
                # No neighbors to extend?
                else:
                    lengths[num] = 1
                    ...
                res = max(res, lengths[num])
        return res