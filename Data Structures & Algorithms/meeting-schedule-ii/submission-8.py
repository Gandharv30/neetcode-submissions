"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        if not intervals:
            return 0
        intervals.sort(key = lambda x:x.start)

        end_time = [intervals[0].end]
        n = len(intervals)
        for i in range(1,n):
            if end_time[0] <= intervals[i].start:
                heapq.heappop(end_time)
            heapq.heappush(end_time,intervals[i].end)
        return len(end_time)