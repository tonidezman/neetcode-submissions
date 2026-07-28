class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        strs.sort(key=lambda x: len(x))
        smallest = strs[0]
        for i in range(0, len(smallest)):
            for word in strs:
                if word[i] != smallest[i]:
                    return smallest[:i]
        return smallest
        