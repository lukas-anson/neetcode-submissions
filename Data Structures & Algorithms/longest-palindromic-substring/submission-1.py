class Solution:
    def longestPalindrome(self, s: str) -> str:

        longest_length = 0
        longest_start_index = 0

        for index in range(len(s)):
            left = index
            right = index

            # odd
            while (left >= 0 and right < len(s) and s[left] == s[right]):
                if (right - left + 1) > longest_length:
                    longest_length = right-left+1
                    longest_start_index = left
                left -= 1
                right += 1

            # even
            left = index
            right = index + 1
            while (left >= 0 and right < len(s) and s[left] == s[right]):
                if (right - left + 1) > longest_length:
                    longest_length = right-left+1
                    longest_start_index = left
                left -= 1
                right += 1

        return s[longest_start_index: longest_start_index + longest_length]



            


        