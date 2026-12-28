# Last updated: 12/28/2026, 10:58:58 PM
class Solution:
    def isValid(self, s: str) -> bool:
        # creating a stack
        # keys are closers and values are openers
        pairs = {")": "(", "}": "{", "]": "["}
        stack = []
        
        for char in s:
           #Check if the character is a CLOSER
            if char in pairs:
                # If stack is empty, there's no opener to match with
                if not stack:
                    return False
                # Check if the top of the stack matches the correct opener
                if stack[-1] == pairs[char]:
                    stack.pop() # Match found!
                else:
                    return False # Mismatch found!
            
            # If it's an OPENER, push it to the stack
            else:
                stack.append(char)
        
        # Final check: If stack is empty, return True. 
        # If things are left in the stack (like "((("), return False.
        return len(stack) == 0
                

        

            