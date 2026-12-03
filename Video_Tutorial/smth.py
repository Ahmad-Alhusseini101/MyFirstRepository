def sum(my_list):
    if len(my_list) == 0:
        return 0
    else:
        number = my_list[-1]
        my_list.pop()
        return number + sum(my_list)
print(sum([1,2,3,4]))