""" Створити функцію, що повертає парні значення з двох списків
"""

def even_list (list1, list2):
    """ Function is waiting for 2 lists of integers
        :param list1: list of integers
        :param list2: list of integers
        :return: even integers
        """
    even_list1 = []
    for element in list1:
        if element % 2 == 0:
            even_list1.append(element)
    for element in list2:
        if element % 2 == 0:
            even_list1.append(element)
    return even_list1


list_1 = [2, 3, 4, 5]
list_2 = [6, 7, 8, 9]
print(even_list(list_1, list_2))
print()
