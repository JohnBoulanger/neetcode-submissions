class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        if not digits: return []

        digitToChar = {
            "2": ["a", "b", "c"],
            "3": ["d", "e", "f"],
            "4": ["g", "h", "i"],
            "5": ["j", "k", "l"],
            "6": ["m", "n", "o"],
            "7": ["p", "q", "r", "s"],
            "8": ["t", "u", "v"],
            "9": ["w", "x", "y",  "z"]
        }

        path, res = [], []

        def backtrack(idx, path):
            if len(path) == len(digits):
                res.append(path[:])
                return

            if idx >= len(digits):
                return
            
            for char in digitToChar[digits[idx]]:
                backtrack(idx + 1, path + char)
    
        backtrack(0, "")
        return res