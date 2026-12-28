"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        delta = 0.00000001
        intervals = [(x.start + delta, True) for x in intervals] + [(x.end - delta, False) for x in intervals]
        intervals.sort(key=lambda x: x[0])
        overlap = 0
        max_overlap = 0

        for val, is_start in intervals:
            if is_start:
                overlap += 1
            else:
                overlap -= 1
            max_overlap = max(max_overlap, overlap)
        return max_overlap