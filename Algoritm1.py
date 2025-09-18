import time

def liner_search(arr,key,size):
    # find numbers less than key in array so liner search
    s = 0 
    for _ in range(size):
        if arr[_] < key:
            s += 1
    return s

n, q = map(int, input().split())
listN = list(map(int, input().split()))
sizeN = len(listN)
start = time.perf_counter()
result = [liner_search(listN,int(input()),sizeN) for _ in range(q)]
for _ in result:
    print(_)
end = time.perf_counter()
r = end - start
print(r)