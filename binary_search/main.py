def binary_search(num_list, num):
    sorted(num_list)
    low = 0
    high = len(num_list) - 1

    while low <= high:

        middle = (low + high) // 2
        choice = num_list[middle]
        print(choice)

        if choice == num:
            return num_list[middle]
        if choice > num:
            high = choice - 1
        else:
            low = choice + 1
    return None


list1 = list(range(100))
print(binary_search(list1, 77))