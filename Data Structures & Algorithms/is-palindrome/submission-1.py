class Solution:
    def isPalindrome(self, s: str) -> bool:
        left_pointer = 0
        right_pointer = len(s) - 1

        while left_pointer < right_pointer:

            while left_pointer < right_pointer and not self.isNum(s[left_pointer]):
                left_pointer += 1
            
            while right_pointer > left_pointer and not self.isNum(s[right_pointer]):
                right_pointer -= 1

            if s[left_pointer].lower() != s[right_pointer].lower():

                return False
            
            else:

                left_pointer += 1
                right_pointer -= 1
        
        return True
    
    def isNum(self, c):
        return (ord('A') <= ord(c) <= ord('Z') or
                ord('a') <= ord(c) <= ord('z') or
                ord('0') <= ord(c) <= ord('9'))
        