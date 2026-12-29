def subsetSum(arr, target, index=0, subset=None):
    if subset is None:
        subset = []

    if target == 0:
        print("Subset:", subset)
        return

    if index == len(arr):
        return

    subset.append(arr[index])

    subsetSum(arr, target - arr[index], index + 1, subset)

    subset.pop()

    subsetSum(arr, target, index + 1, subset)


arr = [3, 4, 5, 2]
target = 7

subsetSum(arr, target)