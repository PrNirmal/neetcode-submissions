class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res=[]
        digit_track={
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz"
        }

        def backtrack(pos,curstr):
            if len(digits)==len(curstr):
                res.append(curstr)
                return
            
            for char in digit_track[digits[pos]]:
                backtrack(pos+1,curstr+char)
        
        if digits:
            backtrack(0,"")

        return res