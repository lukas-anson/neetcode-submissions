from functools import cache

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        @cache
        def dfs(string_index):
            if string_index == len(s):
                return True

            for word in wordDict:
                if s.startswith(word, string_index) and dfs(string_index + len(word)):
                    return True
            return False

        return dfs(0)
        
