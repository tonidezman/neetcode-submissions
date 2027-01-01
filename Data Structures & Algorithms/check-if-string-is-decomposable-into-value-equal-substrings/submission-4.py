def getSameChars(s: str, start: int) -> str:
    i = start
    while i+1 < len(s) and s[i] == s[i+1]:
        i += 1
    return s[start:i+1]
    


class Solution:
    def isDecomposable(self, s: str) -> bool:
        isTwoFound = False
        i = 0
        while i < len(s):
            same_chars = getSameChars(s, i)
            if len(same_chars) % 3 == 0:
                pass
            elif (len(same_chars)-2) % 3 == 0:
                if isTwoFound:
                    return False
                isTwoFound = True
            else:
                if (isTwoFound and len(same_chars) == 2):
                    return False
                if len(same_chars) == 2:
                    isTwoFound = True
                elif len(same_chars) != 3:
                    return False
            i += len(same_chars)
        return isTwoFound