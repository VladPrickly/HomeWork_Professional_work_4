import types

def list_unpack(lst):
    for i in lst:
        if isinstance(i, list):
            list_unpack(i)
        else:
            lst_out.append(i)
    return lst_out

lst_out = []

def flat_generator(list_of_lists):
    list_of_lists_out = list_unpack(list_of_lists)
    i = 0
    while i < len(list_of_lists_out):
        yield list_of_lists_out[i]
        i += 1

''' Проверочные данные'''
# list_input = [
#         [['a'], ['b', 'c']],
#         ['d', 'e', [['f'], 'h'], False],
#         [1, 2, None, [[[[['!']]]]], []]
#     ]
# print(list(flat_generator(list_input)))


def test_4():

    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):

        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']

    assert isinstance(flat_generator(list_of_lists_2), types.GeneratorType)


if __name__ == '__main__':
    test_4()