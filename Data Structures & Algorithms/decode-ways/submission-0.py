from functools import cache
class Solution:
    def numDecodings(self, s: str) -> int:

        @cache
        def dfs(index) -> int:
            if index == len(s):
                return 1

            # if leading 0 take the case where we skip
            if s.startswith("0", index):
                return 0

            ways = dfs(index+1)
            if (index+1 < len(s) and int(s[index:index+2]) < int("27")):
                ways += dfs(index + 2)
            return ways

        return dfs(0)