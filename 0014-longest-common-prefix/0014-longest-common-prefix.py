class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        common = strs[0]
        result = []
        left = 0
        right = 0

        while left < len(common) and right < len(common):
            char = common[right]
            for word in strs[1:]:
                if left >= len(word) or word[left] != char:
                    return "".join(result)

            result.append(char)
            left += 1
            right += 1

        return "".join(result)