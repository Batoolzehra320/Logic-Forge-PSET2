def count_ways_to_summit(n):
    if n==1:
        return 1
    if n==2:
        return 2
    a=1
    b=2
    for i in range(3,n+1):
        current=a+b
        a=b
        b=current
    return current
print(count_ways_to_summit(4))