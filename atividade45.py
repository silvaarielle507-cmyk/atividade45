soma = 0
for i in range(1, 6):
    temp = float(input(f"digite a temperatura{i}:"))
    soma += temp
media = soma / 5
print(f"a media das temperaturas e {media:.2f}°C")
