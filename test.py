import numpy as np
from sorting_algorithms import bubble_sort, selection_sort, insertion_sort, merge_sort_inplace, quick_sort

def main():
    N = 100
    my_array = np.random.randint(1, 71, size=N)
    sorted_list = bubble_sort(my_array.copy())
    sorted_list = insertion_sort(my_array.copy())
    sorted_list = selection_sort(my_array.copy())
    sorted_list = merge_sort_inplace(my_array.copy())
    sorted_list = quick_sort(my_array.copy())

if __name__ == "__main__":
    main()