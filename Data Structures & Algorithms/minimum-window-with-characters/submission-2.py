class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        min_window = []

        # hash maps
        window_counts = {}
        t_counts = {}

        # build out t_map
        for letter in t:
            t_counts[letter] = t_counts.get(letter, 0) + 1

        # have/need
        have = 0
        need = len(t_counts)

        left = 0
        for right in range(len(s)):
            right_letter = s[right]
            window_counts[right_letter] = window_counts.get(right_letter, 0) + 1

            if right_letter in t_counts and window_counts[right_letter] == t_counts[right_letter]:
                have += 1
            
            while have == need:
                min_window.append([left, right])
                left_letter = s[left]
                if left_letter in t_counts:
                    window_counts[left_letter] -= 1
                    if left_letter in t_counts and window_counts[left_letter] < t_counts[left_letter]:
                        have -= 1
                left += 1


        min_value = float("inf")
        output = ""
        for item in min_window:
            if item[1] - item[0] < min_value:
                output = s[item[0]:item[1] + 1]
                min_value = item[1] - item[0]
             
        return output

            





