class Solution:

    def encode(self, strs: List[str]) -> str:
        res=""
        for string in strs:
            length=len(string)
            res+=f"{length}#{string}"
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        res=[]
        i=0
        while i < len(s):
                if s[i].isdigit():
                    num_i=i
                    while s[num_i].isdigit():
                        num_i+=1
                    length = int(s[i:num_i])
                else:
                    i+=1
                res.append(s[num_i+1:num_i+1+length])
                i=num_i
                i+=1+length

        return res

