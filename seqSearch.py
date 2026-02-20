def find_xth_largest_element(arr,x):
    if x > len(arr) or x <= 0:
        return None
    length = len(arr)
    dum = 0
    arr1 = arr.copy()

    for i in range(x):
        for j in range(length):
            if arr1[j] > arr1[dum]:
                dum = j
        arr1[dum] = 0
    return arr[dum]

arr = [10, 4, 3, 50, 23, 90]
x = 3
ans = find_xth_largest_element(arr, x)
if ans is not None:
    print(f"Hasil = {ans}")