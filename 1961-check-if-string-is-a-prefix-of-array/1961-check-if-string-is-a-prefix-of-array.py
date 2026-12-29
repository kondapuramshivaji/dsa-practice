class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        pre=""
        for i in words:
            pre+=i
            if pre==s:
                return True
        return False        