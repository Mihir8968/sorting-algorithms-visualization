import matplotlib.pyplot as plt
from utils import update_bars


def selection_sort(arr):
    n = len(arr)
    plt.ion()
    fig, ax = plt.subplots()
    bars = ax.bar(range(n), arr, width=0.8)
    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]
        for bar, val in zip(bars, arr):
                bar.set_height(val)

        plt.pause(0.1)
    plt.ioff()
    plt.show()
    return arr

# BUBBLE SORT
def bubble_sort(arr):
    n = len(arr)
    plt.ion()
    fig, ax = plt.subplots()
    bars = ax.bar(range(n), arr, width=0.8)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
        for bar, val in zip(bars, arr):
                bar.set_height(val)

        plt.pause(0.1)

    plt.ioff()
    plt.show()
    return arr

# INSERTION SORT
import numpy as np
import matplotlib.pyplot as plt

def insertion_sort(arr):
    n = len(arr)
    plt.ion()
    fig, ax = plt.subplots()
    bars = ax.bar(range(n), arr, width=0.8)

    for i in range(1, n):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

        for bar, val in zip(bars, arr):
            bar.set_height(val)

        plt.pause(0.1)

    plt.ioff()
    plt.show()
    return arr


def merge_sort_inplace(arr):
    n = len(arr)

    # Setup plot once
    plt.ion()
    fig, ax = plt.subplots()
    bars = ax.bar(range(n), arr, width=0.8)
    ax.set_ylim(0, max(arr) * 1.1)

    curr_size = 1
    while curr_size < n:
        for left_start in range(0, n, 2 * curr_size):
            mid = min(left_start + curr_size - 1, n - 1)
            right_end = min(left_start + 2 * curr_size - 1, n - 1)

            if mid < right_end:
                merge_inplace(arr, left_start, mid, right_end)

                # Update bar heights after each merge
                for bar, val in zip(bars, arr):
                    bar.set_height(val)
                plt.pause(0.1)

        curr_size *= 2

    plt.ioff()
    plt.show()
    return arr


def merge_inplace(arr, l, m, r):
    start2 = m + 1

    # If already sorted, nothing to do
    if arr[m] <= arr[start2]:
        return

    while l <= m and start2 <= r:
        if arr[l] <= arr[start2]:
            l += 1
        else:
            value = arr[start2]
            index = start2

            # Shift elements right to insert arr[start2] at position l
            while index > l:
                arr[index] = arr[index - 1]
                index -= 1

            arr[l] = value

            # Update indices
            l += 1
            m += 1
            start2 += 1


def quick_sort(arr):
    n = len(arr)

    # Setup plot once
    plt.ion()
    fig, ax = plt.subplots()
    bars = ax.bar(range(n), arr, width=0.8)
    ax.set_ylim(0, max(arr) * 1.1)

    _quick_sort(arr, 0, n - 1, bars)

    plt.ioff()
    plt.show()
    return arr

def _quick_sort(arr, low, high, bars):
    if low < high:
        p = partition(arr, low, high, bars)
        _quick_sort(arr, low, p - 1, bars)
        _quick_sort(arr, p + 1, high, bars)

def partition(arr, low, high, bars):
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            update_bars(bars, arr)

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    update_bars(bars, arr)
    return i + 1