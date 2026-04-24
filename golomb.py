import math

def golomb_encode(n: int, m: int) -> str:

    q = n // m
    prefix = '1' * q + '0'
    
    r = n - q * m
    c = math.ceil(math.log2(m))
    limit = (2**c) - m
    
    if r < limit:
        suffix = format(r, f'0{c-1}b') if c - 1 > 0 else ''
    else:
        suffix = format(r + limit, f'0{c}b') if c > 0 else ''
        
    return prefix + suffix

dane = [0, 0, 1, 0, 2, 0, 0, 42, 0, 1]

najwieksza_liczba = max(dane)
bit_width = najwieksza_liczba.bit_length()

m = 4 


total_standard_bits = 0
total_golomb_bits = 0

print(f"Największa liczba to {najwieksza_liczba}, więc zwykły zapis wymaga {bit_width} bitów dla KAŻDEJ liczby.\n")

print(f"{'Liczba':<8} | {'Zwykły binarny':<15} | {'Golomb (m=' + str(m) + ')'}")
print("-" * 55)

for liczba in dane:
    standard_bin = format(liczba, f'0{bit_width}b')
    golomb_bin = golomb_encode(liczba, m)
    
    print(f"{liczba:<8} | {standard_bin:<15} | {golomb_bin}")
    
    total_standard_bits += len(standard_bin)
    total_golomb_bits += len(golomb_bin)

print("-" * 55)
print(f"Łączny rozmiar (zwykły binarny): {total_standard_bits} bitów")
print(f"Łączny rozmiar (kod Golomba):    {total_golomb_bits} bitów")


if total_standard_bits > 0:
    zysk = 100 - (total_golomb_bits / total_standard_bits * 100)
    print(f"Zysk z kompresji: {zysk:.1f}%")