# 1. Name:
#      tess hollinger
# 2. Assignment Name:
#      Lab 13 : Segregation Sort Program
# 3. Assignment Description:
#      This program sorts a list of numbers using the segregation sort 
#      algorithm by choosing a middle pivot, swapping values to the correct side, 
#      and recursively sorting each section until the list is in order.
# 4. What was the hardest part? Be as specific as possible.
#       The hardest part of this assignment was figuring out the 
#       recursion and making sure the left and right pointers worked 
#       correctly without causing the program to loop forever.
# 5. How long did it take for you to complete the assignment?
#      2 hours 



def segregation_sort(number_list, start, end):

    if len(number_list) == 0:
        raise ValueError("The list cannot be empty.")

    if start >= end:
        return

    pivot_index = (start + end) // 2
    pivot_value = number_list[pivot_index]

    left = start
    right = end

    while left <= right:

        while left <= end and number_list[left] < pivot_value:
            left += 1

        while right >= start and number_list[right] > pivot_value:
            right -= 1

        if left <= right:
            number_list[left], number_list[right] = (
                number_list[right],
                number_list[left]
            )

            left += 1
            right -= 1

    if start < right:
        left_sort(number_list, start, right)

    if left < end:
        right_sort(number_list, left, end)


def left_sort(number_list, start, end):
    segregation_sort(number_list, start, end)


def right_sort(number_list, start, end):
    segregation_sort(number_list, start, end)


def test_driver():

    print("Test 1")
    number_list = [5, 2, 8, 1, 4]
    segregation_sort(number_list, 0, len(number_list) - 1)
    assert number_list == [1, 2, 4, 5, 8]

    print("Test 2")
    number_list = [4, 2, 4, 1, 2]
    segregation_sort(number_list, 0, len(number_list) - 1)
    assert number_list == [1, 2, 2, 4, 4]

    print("Test 3")
    number_list = [7]
    segregation_sort(number_list, 0, len(number_list) - 1)
    assert number_list == [7]

    print("Test 4")
    number_list = [12]
    segregation_sort(number_list, 0, len(number_list) - 1)
    assert number_list == [12]

    print("Test 5")
    try:
        number_list = [2, "dog", 5]
        segregation_sort(number_list, 0, len(number_list) - 1)
        assert False
    except TypeError:
        pass

    print("Test 6")
    try:
        number_list = []
        segregation_sort(number_list, 0, len(number_list) - 1)
        assert False
    except ValueError:
        pass

    print("All tests passed!")


def main():

    number_list = [
        2, 8, 1, 9, 5,
        3, 7, 4, 6, 10,
        14, 19, 11, 18, 15,
        12, 20, 13, 17, 16
    ]

    print("Original List:")
    print(number_list)

    segregation_sort(number_list, 0, len(number_list) - 1)

    print("\nSorted List:")
    print(number_list)

    print()

    test_driver()


main()