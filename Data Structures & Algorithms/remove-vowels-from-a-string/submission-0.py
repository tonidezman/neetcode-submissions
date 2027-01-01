class Solution:
    def removeVowels(self, s: str) -> str:
        res = []
        vowels = set(list('aeiou'))
        for c in s:
            if c not in vowels:
                res.append(c)
        return "".join(res)
