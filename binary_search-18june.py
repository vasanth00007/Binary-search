def bs(arr, tar):
    l = 0
    r = len(arr) - 1

    while l <= r:
        m = (l + r) // 2

        if arr[m] == tar:
            return m 
        elif arr[m] < tar:
            l = m + 1
        else:
            r = m - 1

    return -1  

arr = [1, 3, 5, 7, 9, 11]
tar = 7

ans = bs(arr, tar)
print("Element found at index:",ans)