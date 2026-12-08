class Solution:
    def isHappy(self, n: int) -> bool:

        hash_set = set()

        while n not in hash_set:
            hash_set.add(n)
            n = self.sumOfSquared(n)

            if n == 1:
                return True
            
        return False





    def sumOfSquared(self, n: int) -> int:

        output = 0
        while n:
            digit = n % 10
            print(digit)
            digit = digit ** 2
            output += digit
            n = n // 10
        return output
