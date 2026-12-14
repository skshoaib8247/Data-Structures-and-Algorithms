# class Solution:
#     def isIsomorphic(self, s: str, t: str) -> bool:
#         dict = {}

#         for i in range(len(s)):
#             if s[i] not in dict:
#                 dict[s[i]] = t[i]
#             else:
#                 if dict[s[i]]!=t[i]:
#                     return False
#         return True
# s = "badc"
# t = "baba"
# Expected output: False
# Your code returns: True
class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        dict = {}
        used = set()

        for i in range(len(s)):
            if s[i] not in dict:
                if t[i] in used:
                    return False
                dict[s[i]] = t[i]
                used.add(t[i])
            else:
                if dict[s[i]] != t[i]:
                    return False

        return True