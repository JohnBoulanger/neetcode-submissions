class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        strToInt = {
            "0": 0,
            "1": 1,
            "2": 2,
            "3": 3,
            "4": 4,
            "5": 5,
            "6": 6,
            "7": 7,
            "8": 8,
            "9": 9
        }

        digit1, digit2 = len(num1), len(num2)
        int1, int2 = 0, 0
        for d in num1:
            int1 += strToInt[d] * (10**(digit1-1))
            digit1 -= 1
        for d in num2:
            int2 += strToInt[d] * (10**(digit2-1))
            digit2 -= 1

        print(int1, int2)

        return str(int1 * int2)

        