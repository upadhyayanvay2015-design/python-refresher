def is_disarium(num):
    digits = str(num)
    total = sum(int(digit) ** (i+1)
    for i, digit in enumerate(digits))
    return total == num
print(is_disarium(135))