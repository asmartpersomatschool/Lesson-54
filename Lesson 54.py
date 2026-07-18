#A Python program with five PARTs that uses bitwise operations to check powers and compute large exponents. Students begin by watching n & (n-1) strip the rightmost bit from 12, then use that trick in a loop to classify six numbers as powers of 2 or not. They extend the check to detect powers of 4 (even bit position) and powers of 8 (bit position divisible by 3) using right-shifting and modulo, then finish by computing three large exponents in O(log y) steps with binary exponentiation.
print("--- PART 1: Bit-Stripping Experiment ---")
n = 12
result = n & (n - 1)

print(f"Original number (n):        {n:<3} | Binary: {bin(n)[2:]:>08}")
print(f"Subtracted number (n-1):    {n-1:<3} | Binary: {bin(n-1)[2:]:>08}")
print(f"Bitwise AND (n & (n-1)):    {result:<3} | Binary: {bin(result)[2:]:>08}")
print("Notice how the lowest set bit (the 4s place) has been turned off!\n")
print("--- PART 2: Power of 2 Classifier ---")
test_numbers_p2 = [0, 1, 16, 24, 64, 99]

for num in test_numbers_p2:
    if num > 0 and (num & (num - 1)) == 0:
        print(f"Number {num:>2} IS a power of 2.")
    else:
        print(f"Number {num:>2} is NOT a power of 2.")
print()

print("--- PART 3: Power of 4 Detector ---")
test_numbers_p4 = [1, 4, 8, 16, 32, 64]

for num in test_numbers_p4:
    if num > 0 and (num & (num - 1)) == 0:
        temp = num
        position = 0
        while temp > 1:
            temp >>= 1
            position += 1
        if position % 2 == 0:
            print(f"Number {num:>2} IS a power of 4 (Bit index {position}).")
            continue  
    print(f"Number {num:>2} is NOT a power of 4.")
print()

print("--- PART 4: Power of 8 Detector ---")
test_numbers_p8 = [1, 4, 8, 32, 64, 512]
for num in test_numbers_p8:
    if num > 0 and (num & (num - 1)) == 0:
        temp = num
        position = 0
        while temp > 1:
            temp >>= 1
            position += 1
        if position % 3 == 0:
            print(f"Number {num:>3} IS a power of 8 (Bit Index {position}).")
            continue
    print(f"Number {num:>3} is NOT a power of 8.")
print()

print("--- PART 5: Binary Exponentiation Calculator ---")

def power_log_y(x, y):
    result = 1
    base = x
    exponent = y
    while exponent > 0:
        if exponent & 1:
            result *= base
        base *= base
        exponent >>= 1
    return result
test_cases = [
    (2, 10),
    (3, 13),
    (5, 7)
]

for base, exp in test_cases:
    calc_val = power_log_y(base, exp)
    print(f"Calculation: {base}^{exp:<2} = {calc_val}")