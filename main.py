def string_addition(I1: str, I2: str, base: int) -> str:
    I1_len = len(I1)
    I2_len = len(I2)
    result_len = max(I1_len, I2_len) + 1
    I1 = I1.zfill(result_len)
    I2 = I2.zfill(result_len)
    carry = 0
    result = ""

    for i in range(result_len):
        sum1 = int(I1[-1 - i])
        sum2 = int(I2[-1 - i])
        totalSum = sum1 + sum2 + carry
        carry = totalSum//base
        digit = totalSum%base
        result = str(digit) + result
    result = result.lstrip("0")
    return result if result else "0"

def string_subtraction(I1: str, I2: str, base: int) -> str:
    I1_len = len(I1)
    I2_len = len(I2)
    result_len = max(I1_len, I2_len)
    I1 = I1.zfill(result_len)
    I2 = I2.zfill(result_len)
    carry = 0
    result = ""

    for i in range(result_len):
        sum1 = int(I1[-1 - i]) - carry
        sum2 = int(I2[-1 - i])
        carry = 0
        if sum1 < sum2:
            sum1 += base
            carry = 1
        digit = sum1 - sum2
        result = str(digit) + result
    result = result.lstrip("0")
    return result if result else "0"

def base_case_multiplier(A:str, B:str, base) -> str:
    digits = ""
    product = int(A, base) * int(B, base)
    while product > 0:
        digits = str(product % base) + digits
        product //= base
    return digits

def karatsuba(A: str, B: str, base: int) -> str:
    n = max(len(A), len(B))
    if n <= 4:
        return base_case_multiplier(A, B, base) 
    A = A.zfill(n)
    B = B.zfill(n)
    k = n // 2
    #Split the numbers
    a1 = A[:-k]
    a0 = A[-k:]
    b1 = B[:-k]
    b0 = B[-k:]
    #prepare for P1
    sumA = string_addition(a0, a1, base)
    sumB = string_addition(b0, b1, base)
    #Solve three subproblems
    P0 = karatsuba(a0, b0, base)
    P2 = karatsuba(a1, b1, base)
    P1 = karatsuba(sumA, sumB, base)
    #Prepare for equation P2*B^2k+(P1-P2-P0)*B^k+P0
    #Subtraction for middle term P1-P2-P0
    sub = string_subtraction(P1, P2, base)
    sub = string_subtraction(sub, P0, base)
    #Padding for multiplying by B^k and B^2k
    subPad = sub + '0' * k 
    P2Pad = P2 + '0' * (2 * k)
    #Combine the results of the four subproblem 
    result = string_addition(string_addition(P2Pad, subPad, base), P0, base)
    return result.lstrip('0') or '0'

input = input("")
I1, I2, base_str = input.split()
base = int(base_str)
addition = string_addition(I1, I2, base)
multiplication = karatsuba(I1, I2, base)
print(f"{addition} {multiplication} 0")