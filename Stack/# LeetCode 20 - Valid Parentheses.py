# LeetCode 20 - Valid Parentheses
# Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.
# An input string is valid if:
# Open brackets must be closed by the same type of brackets.
# Open brackets must be closed in the correct order.
# Every close bracket has a corresponding open bracket of the same type.

s = input("Enter parentheses string: ")
openingstack = []
valid = True
size = len(s)
for i in range(size):
    if (s[i]=="(") or (s[i]=="{") or (s[i]=="["):
        openingstack.append(s[i]) # push opening bracket characters to the stack
    else:
        if (i ==0) and ((s[i]==")") or (s[i]=="}")or (s[i]=="]")):
            valid = False
            break
        else :
            if len(openingstack) > 0: # Check if we have matching number of opening and closing parentheses
                if s[i] == ")" and openingstack[-1] == "(":
                    openingstack.pop() # pair found , remove from opening stack
                    continue
                if s[i] == "}" and openingstack[-1] == "{":
                    openingstack.pop() # pair found , remove from opening stack
                    continue
                if s[i] == "]" and openingstack[-1] == "[":
                    openingstack.pop() # pair found , remove from opening stack
                    continue
            else:
                valid = False
                break
if len(openingstack) > 0:
    valid = False

if valid:
    print(f"{s} is valid.")
else:
    print(f"{s} is invalid.")

#--------------------------------------------------------------------------------------------------------------------------------------

# AI Version - More efficient - Uses dictionary
s = input("Enter parentheses string: ")
openingstack = []
valid = True

# Map closing brackets to their matching opening brackets
bracket_map = {")": "(", "}": "{", "]": "["}

for char in s:
    # If it is an opening bracket, push it to the stack
    if char in bracket_map.values():
        openingstack.append(char)
        
    # If it is a closing bracket
    elif char in bracket_map:
        # Check if stack is empty OR if the top of the stack does not match
        if not openingstack or openingstack[-1] != bracket_map[char]:
            valid = False
            break
        else:
            openingstack.pop() # Match found, remove from stack

# If there are leftovers in the stack, it's invalid
if openingstack:
    valid = False

if valid:
    print(f"{s} is valid.")
else:
    print(f"{s} is invalid.")
                
            