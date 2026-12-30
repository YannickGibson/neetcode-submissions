class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set()
        arr_starts = set()

        # nums = [2,20,4,10,3,4,5]
        # seen = {2, 20, 4, 10, 3, 5}
        # arr_starts = {2, 20, 3, 10}

        for num in nums:
            if num not in seen:
                # Does it extend from both sides?
                if num - 1 in seen and num + 1 in seen:
                    # Merge: remove other left end
                    arr_starts.remove(num + 1)
                # Does it extend from left?
                elif num + 1 in seen:
                    # Shift start
                    arr_starts.remove(num + 1)
                    arr_starts.add(num)
                # Does it extend from right?
                elif num - 1 in seen:
                    ...
                # No neighbors to extend?
                else:
                    # Create new consecutive sequence
                    arr_starts.add(num)
                    ...
                seen.add(num)


        # Sweep from lefts and find largest subsequence
        res = 0
        for start in arr_starts:
            length = 1
            while start + length in seen:
                length += 1
            res = max(length, res)
        return res