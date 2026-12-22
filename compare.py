class Solution:
    def compress(self, chars: list[str]) -> int:

        
        data = ""
        num_of_char = 1
        pointer = 1
        ans = []

        for c in range(len(chars)):
            if pointer == len(chars):
                if num_of_char < 2:
                    data += chars[c]
                    break
                data += chars[c] + str(num_of_char)
                break
            if chars[c] == chars[pointer]:
                num_of_char += 1
                if pointer == len(chars):
                    if num_of_char < 2:
                        data += chars[c]
                    else:
                        data += chars[c] + str(num_of_char)
                pointer += 1
            else:
                if num_of_char < 2:
                    data += chars[c]
                else:
                    data += chars[c] + str(num_of_char)
                pointer += 1
                num_of_char = 1
        for d in data :
            ans.append(str(d))

        print(ans)
        chars.clear()
        chars.extend(ans)
        
        
        return len(ans)

        


chars = ["a", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b"]

sol = Solution()
ans = sol.compress(chars)
print(ans)