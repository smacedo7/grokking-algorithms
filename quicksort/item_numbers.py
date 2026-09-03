def len2(arr):
    if not arr:
        return 0
    return 1 + len2(arr[1:])


print(len2([1, 2, 3, 4, 5]))
