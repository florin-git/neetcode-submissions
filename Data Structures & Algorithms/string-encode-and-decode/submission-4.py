class Solution:

    def encode(self, strs: List[str]) -> str:
        # 5#hello5#world
        encoded_string = []

        for s in strs:
            encoded_string.append(f"{len(s)}#{s}")

        return "".join(encoded_string)

    def decode(self, s: str) -> List[str]:
        
        strs =  []
        i = 0
        while i < len(s):
            j = 0
            while s[i + j] != "#":
                j += 1
            
            num = int(s[i: i + j])
            strs.append(s[i + j + 1: i + j + 1 + num])
            i += j + 1 + num

        return strs