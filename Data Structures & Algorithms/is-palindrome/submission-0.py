class Solution:
    def isPalindrome(self, s: str) -> bool:
        if len(s) <=1:
            return True

        s = s.strip()
        s = s.lower()

        """symbols = [",", " ", ":", ".", "/", "@", "#", "#", "!", "%", "^", "&", "*", "(", ")", "_", , ]
        for symbol in symbols:
            s = s.replace(symbol, "")"""
        s = "".join(char for char in s if char.isalnum())
        print(s)


        l, r = 0, len(s) - 1
        print(l, r)
        while r > l:
            if s[r] != s[l]:
                return False
            l += 1
            r -= 1
        return True
            