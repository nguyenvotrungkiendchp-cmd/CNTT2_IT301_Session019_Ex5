def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] > right[j]:
            result.append(right[j])
            j += 1
        else:
            result.append(left[i])
            i += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def merge_sort(a):
    if len(a) <= 1:
        return a[:]

    mid = len(a) // 2

    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])

    return merge(left, right)


if __name__ == "__main__":
    a = [8, 3, 5, 1, 9, 2, 7, 4, 6]
    print("Danh sach ban dau:", a)
    print("Danh sach sau khi sap xep:", merge_sort(a))
