def cube(num):
    return num*num*num

def times_3(num):
    if num %3 == 0:
        return cube(num)
        
    else:
        return False
print(times_3(8))
print(times_3(12))