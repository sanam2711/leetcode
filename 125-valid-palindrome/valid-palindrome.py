class Solution(object):
    def isPalindrome(self, s):

        s = s.lower()

        cleaned = ""

        for i in s:
            if i.isalnum():
                cleaned += i

        if cleaned == cleaned[::-1]:
            return True
        else:
            return False