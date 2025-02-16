# this program calulates sales tax

p = 75.34
t = 7.25/100

tax = p*t

cost = p+tax

print(f'Item Price:${p}')
print(f'Sales Tax:7.25%:${t:.2f}')
print(f'Total Cost:${cost:.2f}')