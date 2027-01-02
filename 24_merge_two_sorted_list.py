def merge_sorted_lists(list1: list[int], list2: list[int]) -> list[int]:
    merged = []
    i = j = 0

    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            merged.append(list1[i])
            i += 1
        else:
            merged.append(list2[j])
            j += 1

    # Append remaining elements from whichever list isn't finished
    merged.extend(list1[i:])
    merged.extend(list2[j:])

    return merged

print(merge_sorted_lists([1, 2, 4], [1, 3, 4]))  # [1, 1, 2, 3, 4, 4]
