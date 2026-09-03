def sum1(arr):
    soma = 0
    if not arr:
        return 0
    else:
        if len(arr) == 1:
            return arr[0]
        else:
            soma += arr[0] + sum1(arr[1:]) 
    return soma


print(sum1([2, 4, 6]))


def sum2(arr):
    if not arr:
        return 0
    return arr[0] + sum2(arr[1:])
