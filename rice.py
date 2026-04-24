def rice_encode(n: int, m: int) -> str:
    q = n >> m
    prefix = '1' * q + '0'
    
    if m > 0:
        r = n & ((1 << m) - 1)
        suffix = format(r, f'0{m}b')
    else:
        suffix = ''
        
    return prefix + suffix

dane = [0, 0, 1, 0, 2, 0, 0, 42, 0, 1]

najwieksza_liczba = max(dane)
bit_width = najwieksza_liczba.bit_length()

m = 2 

total_standard_bits = 0
total_rice_bits = 0

print(f"Największa liczba to {najwieksza_liczba}, więc zwykły zapis wymaga {bit_width} bitów dla KAŻDEJ liczby.\n")

print(f"{'Liczba':<8} | {'Zwykły binarny':<15} | {'Rice (m=' + str(m) + ')'}")
print("-" * 55)

for liczba in dane:
    standard_bin = format(liczba, f'0{bit_width}b')
    rice_bin = rice_encode(liczba, m)
    
    print(f"{liczba:<8} | {standard_bin:<15} | {rice_bin}")
    
    total_standard_bits += len(standard_bin)
    total_rice_bits += len(rice_bin)

print("-" * 55)
print(f"Łączny rozmiar (zwykły binarny): {total_standard_bits} bitów")
print(f"Łączny rozmiar (kod Rice'a):     {total_rice_bits} bitów")

if total_standard_bits > 0:
    zysk = 100 - (total_rice_bits / total_standard_bits * 100)
    print(f"Zysk z kompresji: {zysk:.1f}%")