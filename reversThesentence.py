class Solution:
    def reversTheSentance(self, s:str) -> str:

        s_lsit = s.split()
        s_lsit.reverse()

        ans = ""
        for word in s_lsit:
            ans += word + " "

        return ans.strip()



s = "the sky is blue"
sol = Solution()
ans = sol.reversTheSentance(s)
print(ans)