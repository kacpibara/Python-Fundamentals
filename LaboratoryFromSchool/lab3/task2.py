first = 0
second = 1
fibonacci = 0

for i in range(0, 11):
    print(f'F({i}) = {first}')
    fibonacci = first + second
    first = second
    second = fibonacci