

def bubble_sort(arr):
    n = len(arr)
    
    # Iterate thourgh the indexes, not the values
    for i in range(n):
        swapped = False

        for j in range(n - 1 - i):
            print(f"Array: {arr}| i={i} | j={j}")

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                print("Swapped!")
                swapped = True

        if not swapped:
            break

    return arr


if __name__ == "__main__":

    edge_cases = {
        "empty_list": [],
        "single_element": [5],
        "two_elements_sorted": [1, 2],
        "two_elements_reversed": [2, 1],
        "ordered_list": [1, 2, 3, 5, 8],
        "unordered_list": [5, 3, 8, 2, 1],
        "all_equal_elements": [7, 7, 7, 7]
    }

    print(bubble_sort(edge_cases["all_equal_elements"]))