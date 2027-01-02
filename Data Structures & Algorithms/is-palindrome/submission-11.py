class Solution:
    def isPalindrome(self, s: str) -> bool:
        beg=0
        end=len(s)-1
        if len(s)==0 :
            return True

        while (beg < end):
            if not (s[beg].isalnum()):
                    beg+=1
            elif not (s[end].isalnum()):
                    end=end-1
            elif s[beg].lower()!=s[end].lower():
                return False
            else:
                beg+=1
                end=end-1
        return True 