def SecondLrgest(arr):
    n = len(arr)
    
    largest = -1
    secondlargest = -1


    for i in range(n): 
        if arr[i] > largest:
            secondlargest = largest
            largest = arr[i]
        elif arr[i] < largest and arr[i] > secondlargest:
            secondlargest = arr[i]
    return secondlargest

if __name__ == "__main__":
    arr = [10, 5, 8, 4, 3]
    print(SecondLrgest(arr))
