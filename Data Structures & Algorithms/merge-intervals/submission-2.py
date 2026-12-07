class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        intervals.sort(key=lambda i: i[0])

        answer_list = [intervals[0]]

        for start, end in intervals[1:]:
            last_end = answer_list[-1][1]

            if start <= last_end:
                answer_list[-1][1] = max(last_end, end)
            else:
                answer_list.append([start, end])
            
        return answer_list
