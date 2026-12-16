
def is_palindrome(s):
    left, right = 0, len(s) - 1

    while left < right:

        # Skip non-alphanumeric characters from the left
        if not s[left].isalnum():
            left += 1
            continue

        # Skip non-alphanumeric characters from the right
        if not s[right].isalnum():
            right -= 1
            continue

        # Compare characters ignoring case
        if s[left].lower() != s[right].lower():
            return False

        # Move both pointers inward
        left += 1
        right -= 1

    return True


print(is_palindrome("A man, a plan, a canal: Panama"))
print(is_palindrome("race a car"))
print(is_palindrome(" "))
