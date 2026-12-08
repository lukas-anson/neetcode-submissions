class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        
        hash_map = {}

        for index, value in enumerate(s):
            hash_map[value] = index


        start = 0
        end = 0
        answer = []

        for index, value in enumerate(s):
            values_end = hash_map[value]

            end = max(values_end, end)

            if index == end:
                answer.append(1 + (end - start))
                start = index + 1
        return answer



# xyxxyzbzbbisl