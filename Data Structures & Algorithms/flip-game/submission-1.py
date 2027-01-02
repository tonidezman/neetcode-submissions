class Solution:
    def generatePossibleNextMoves(self, currentState: str) -> list[str]:
        arr = list(currentState)
        res = []
        for i in range(len(arr) - 1):
            if arr[i] == "+" and arr[i + 1] == "+":
                arr[i] = "-"
                arr[i + 1] = "-"
                res.append("".join(arr))
                arr[i] = "+"
                arr[i + 1] = "+"
        return res
