class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # [3,4,5,6,1,2],
        #        i m j
        #  0 1 2 3 4 5 (j - i)//2 = (8 - 3) // 2 = 5//2 = 2
        # [6,1,2,3,4,5]
        #      j i
        # j = 8, i = 3

        l,r = 0, len(nums) - 1
        while l <= r:
            m = (r + l) // 2
            # 0 1 2 3 4 5
            # 3 4 5 6 1 2
            # l   m     r
            #       l m r
            # l = 0 -> 3
            # r = 5 -> 2
            # m = 2 -> 5
            # target = 1
            if nums[m] == target:
                return m
            if nums[l] <= nums[m]:  # Left part is sorted
                if nums[m] < target or nums[l] > target:  # its in right
                    l = m + 1
                elif nums[m] > target:  # its in left
                    r = m - 1
            else:  #  Right part is sorted
                if nums[m] > target or nums[r] < target:
                    r = m - 1
                elif nums[m] < target:
                    l = m + 1
        return -1