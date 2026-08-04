# 1. Name:
#      Tess Hollinger  
# 2. Assignment Name:
#      Lab 09 : Sub-List Sort Program
# 3. Assignment Description:
#      This program sorts a built-in list of 20 numbers using Sub-List Sort.
# 4. What was the hardest part? Be as specific as possible.
#      The hardest part of this assignment was figuring out the while loops
#      in the sub_list_sort() function and making sure all the logic worked together 
#     correctly. It was a little confusing to keep track of where each sorted sub-list 
#     started and ended, and I had to do quite a bit of testing to make sure the  
#     program merged everything properly without skipping values or creating wierd errors.
# 5. How long did it take for you to complete the assignment?
#      This took me 2 hours and 30 min 


def combine(source_array, destination_array, begin1, begin2, end2):
    end1 = begin2

    for i in range(begin1, end2):
        if begin1 < end1 and (begin2 == end2 or source_array[begin1] <= source_array[begin2]):
            destination_array[i] = source_array[begin1]
            begin1 += 1
        else:
            destination_array[i] = source_array[begin2]
            begin2 += 1


def sub_list_sort(array):
    size = len(array)

    if size <= 1:
        print(array)
        return array.copy()

    source_array = array.copy()
    destination_array = [0] * size
    num = 2
    pass_num = 1

    print("Start:")
    print(source_array)
    print()

    while num > 1:
        num = 0
        begin1 = 0

        while begin1 < size:
            end1 = begin1 + 1

            while end1 < size and source_array[end1 - 1] <= source_array[end1]:
                end1 += 1

            begin2 = end1

            if begin2 < size:
                end2 = begin2 + 1
            else:
                end2 = begin2

            while end2 < size and source_array[end2 - 1] <= source_array[end2]:
                end2 += 1

            num += 1
            combine(source_array, destination_array, begin1, begin2, end2)
            begin1 = end2

        source_array, destination_array = destination_array, source_array

        print("Pass", pass_num)
        print(source_array)
        print()

        pass_num += 1

    return source_array

# this is the driver or the test cases for the program
def run_tests():

    print("Test 1: Already Sorted List")
    if sub_list_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]:
        print("PASSED")
    else:
        print("FAIL")

    print()

    print("Test 2: Reverse Sorted List")
    if sub_list_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]:
        print("PASSED")
    else:
        print("FAIL")

    print()

    print("Test 3: Mixed Sorted Sub-Lists")
    if sub_list_sort([1, 3, 5, 2, 4, 6]) == [1, 2, 3, 4, 5, 6]:
        print("PASSED")
    else:
        print("FAIL")

    print()

    print("Test 4: List With Duplicates")
    if sub_list_sort([4, 2, 4, 1, 2]) == [1, 2, 2, 4, 4]:
        print("PASSED")
    else:
        print("FAIL")

    print()

    print("Test 5: One Value")
    if sub_list_sort([7]) == [7]:
        print("PASSED")
    else:
        print("FAIL")

    print()

    print("Test 6: Empty List")
    if sub_list_sort([]) == []:
        print("PASSED")
    else:
        print("FAIL")

    print()


def main():

    print("Driver test cases")
    print("----------------------")
    run_tests()

    print("\n")
    print("Working example")
    print("----------------------")

    numbers = [
        18, 4, 7, 12, 3,
        9, 15, 1, 6, 20,
        11, 2, 17, 5, 13,
        8, 14, 10, 19, 16
    ]

    sorted_numbers = sub_list_sort(numbers)

    print("Final Sorted List:")
    print(sorted_numbers)


main()