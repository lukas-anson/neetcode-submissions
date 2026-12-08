class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        
        digits_string = ""

        for digit in digits:
            digits_string += str(digit)

        digits_string = str(int(digits_string) + 1)

        answer = []

        for letter in digits_string:
            answer.append(int(letter))

        return answer

        