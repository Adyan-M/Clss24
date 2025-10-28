def count_bit_swap(a,b):
    xor_result = a ^ b

    count = 0

    while xor_result > 0:
        count += xor_result & 1
        xor_result >>= 1
    return count
num1 = 29
num2 = 30
print(f"Number of bits to swap between {num1} and {num2}: {count_bit_swap(num1,num2)}")