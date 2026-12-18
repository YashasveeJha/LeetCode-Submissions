class Solution:
    def myAtoi(self, s: str) -> int:
        INT_MAX = 2**31 - 1  # 2147483647
        INT_MIN = -(2**31)  # -2147483648

        i = 0
        n = len(s)

        # 1. Ignore leading whitespace
        while i < n and s[i] == " ":
            i += 1

        # 2. Check for sign
        sign = 1
        if i < n and (s[i] == "+" or s[i] == "-"):
            if s[i] == "-":
                sign = -1
            i += 1

        # 3. Convert digits and handle 32-bit overflow
        result = 0
        while i < n and s[i].isdigit():
            digit = ord(s[i]) - ord("0")

            # Check for overflow before multiplying by 10 and adding the digit
            if result > (INT_MAX - digit) // 10:
                return INT_MAX if sign == 1 else INT_MIN

            result = result * 10 + digit
            i += 1

        return sign * result
