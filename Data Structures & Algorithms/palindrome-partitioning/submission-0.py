class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        curr = []

        n = len(s)

        def isPalindrome(sub):
            return sub == sub[::-1]

        def backtrack(i):
            if i == n:
                res.append(curr[:])
                return 

            for end in range(i, n):
                sub = s[i:end+1]

                if not isPalindrome(sub):
                    continue
                curr.append(sub)
                backtrack(end+1)
                curr.pop()

        backtrack(0)


        return res

            
