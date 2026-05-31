def function(a, b, c, d):
    def add(b, c):
        return b + c
    sum = add(b, c)

    def multiply(a, sum):
        return a * sum
    product = multiply(a, sum)

    def power(d, product):
        return pow(product, d)
    result = power(d, product)

    return result

def function_lambda(a, b, c, d):
    add = lambda b, c: b + c
    sum = add(b, c)

    multiply = lambda a, sum: a * sum
    product = multiply(a, sum)

    power = lambda d, product: pow(product, d)
    result = power(d, product)

    return result

print(function(2, 2, 2, 2))
print(function_lambda(2, 2, 2, 2))