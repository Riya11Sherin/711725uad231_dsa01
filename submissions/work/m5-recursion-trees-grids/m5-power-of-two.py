def is_power_of_two(n):
    # Base case
    if n == 1:
        return True

    # Not a power of two
    if n <= 0 or n % 2 != 0:
        return False

    # Recursive call: divide by 2
    return is_power_of_two(n // 2)


print(is_power_of_two(1))
print(is_power_of_two(16))
print(is_power_of_two(3))