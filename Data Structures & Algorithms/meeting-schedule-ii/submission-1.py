"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        # [0, 5, 15]
        # [10, 20, 40]

        # if p_start < p_end: add 1 and increment p_start by 1
        # if p_start > p_end: increment p_end by 1


        sorted_start = []
        sorted_end = []

        for interval in intervals:
            sorted_start.append(interval.start)
            sorted_end.append(interval.end)

        sorted_start.sort()
        sorted_end.sort()

        p_start = 0
        p_end = 0
        total_rooms = 0
        local_meeting_max = 0

        while p_start < len(sorted_start):
            if sorted_start[p_start] < sorted_end[p_end]:
                local_meeting_max += 1
                p_start += 1
            else:
                p_end += 1
                local_meeting_max -= 1

            total_rooms = max(total_rooms, local_meeting_max)

        return total_rooms
