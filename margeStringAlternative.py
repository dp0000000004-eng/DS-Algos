class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        word = ""

        tracker = 0
        max_range = max(len(word1), len(word2))

        for _ in range(max_range):
            word += word1[tracker] if tracker < len(word1) else ""
            for _ in range(max_range):
                word += word2[tracker] if tracker < len(word2) else ""
                tracker += 1
                break



        return word 




word1 = "da"
word2 = "rupa"

sol = Solution()
print(sol.mergeAlternately(word1, word2))