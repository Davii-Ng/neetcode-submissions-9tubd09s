class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits: return []
        mapping =  {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz",
        }

        res = []
        n = len(digits)

        def backtrack(i, curr):
            if len(curr) == n:
                res.append(''.join(curr))
                return 

            for j in range(len(mapping[digits[i]])):
                curr.append(mapping[digits[i]][j])
                backtrack(i+1, curr)
                curr.pop()

            return res

        backtrack(0, [])

        return res 