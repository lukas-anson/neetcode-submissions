class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        
        intervals.append(newInterval)

        intervals.sort(key=lambda i: i[0])

        answer_list = [intervals[0]]

        for start, end in intervals[1:]:
            last_stop = answer_list[-1][1]

            if start <= last_stop:
                answer_list[-1][1] = max(last_stop, end)

            else:
                answer_list.append([start, end])

        return answer_list