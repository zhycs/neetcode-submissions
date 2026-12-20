class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += str(len(s)) + "#"
            encoded += s
        return encoded


    def decode(self, s: str) -> List[str]:
        strs = []
        i = 0

        while i < len(s):
            l = ""
            while s[i] != "#":
                l += s[i] 
                i += 1
            i += 1

            if int(l) == 0:
                strs.append("")
            elif int(l) > 0:
                strs.append(s[i:i+int(l)])
                i += int(l)

        return strs



