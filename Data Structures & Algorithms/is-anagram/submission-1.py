class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        alphas = [0] *27

        for char in s:
            idx = ord(char) - 97 if ord(char) > 95 else ord(char) - 65
            alphas[idx] += 1
        
        for char in t:
            idx = ord(char) - 97 if ord(char) > 95 else ord(char) - 65
            alphas[idx] -= 1

        for value in alphas:
            if value != 0:
                return False

        return True
