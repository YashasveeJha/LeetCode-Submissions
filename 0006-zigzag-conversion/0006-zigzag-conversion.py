class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or numRows >= len(s):
            return s

        rows = [[] for _ in range(numRows)]
        row, step = 0, 1

        for c in s:
            rows[row].append(c)
            if row == 0:
                step = 1                # hit the top: go down
            elif row == numRows - 1:
                step = -1               # hit the bottom: go up
            row += step

        return "".join("".join(r) for r in rows)