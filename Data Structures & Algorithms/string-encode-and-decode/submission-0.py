class Solution:

    def encode(self, strs: List[str]) -> str:
        final = []

        for word in strs:
            final.append(str(len(word)) + "#" + word)
        
        return "".join(final)

    def decode(self, s: str) -> List[str]:
        final = []
        idx = 0

        while idx < len(s):
            j = idx
            while s[j] != "#":         
                j += 1
            dist = int(s[idx:j])        
            word_start = j + 1
            final.append(s[word_start:word_start + dist])
            idx = word_start + dist     

        return final
