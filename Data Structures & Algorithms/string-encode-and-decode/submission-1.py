class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for i in strs:
            encode = "".join(chr(ord(ch) + 1) for ch in i)
            encoded += str(len(encode)) + "#" + encode        
        return encoded

    def decode(self, s: str) -> List[str]:
        res_lis = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            lenght = int(s[i:j])

            j += 1
            word = s[j:j+lenght]
            decoded = "".join(chr(ord(ch)-1) for ch in word)
            res_lis.append(decoded)
            i = j + lenght
        return res_lis