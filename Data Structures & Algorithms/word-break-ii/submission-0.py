from functools import cache

class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:

        @cache
        def dfs(word_index):
            if word_index >= len(s):
                return [""]

            res = []
            for word in wordDict:
                if s.startswith(word, word_index):
                    for rest in dfs(word_index + len(word)):
                        if rest:
                            res.append(word + " " + rest)
                        else:
                            res.append(word)
            return res
        return dfs(0)


       