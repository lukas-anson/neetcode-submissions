class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        
        intervals.sort(key=lambda i: i[0])

        # [[1,2], [1,4], [2,4]]]

        # go through each item and compare if there's an overlap then remove the one that ends later

        answer_list = [intervals[0]]


        for start, end in intervals:
            last_end = answer_list[-1][1]
            if start < last_end:
                if last_end > end:
                    answer_list[-1] = [start, end]
            else:
                answer_list.append([start,end])
            

        return len(intervals) - len(answer_list)


