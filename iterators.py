class FlatIterator:
    def __init__(self, list_of_list):
        self.stack = [(list_of_list, 0)]  

    def __iter__(self):
        return self

    def __next__(self):
        while self.stack:
            current_list, index = self.stack[-1]

            if index >= len(current_list):
                self.stack.pop()
                continue

            item = current_list[index]
   
            self.stack[-1] = (current_list, index + 1)

            if isinstance(item, list):
                self.stack.append((item, 0))
                continue

            return item

        raise StopIteration

def test_1():
   
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

    nested_empty = [
        [ [], [ [], [] ] ],
        [1],
        [ [], 2, [] ]
    ]
    expected_nested_empty = [1, 2]
    assert list(FlatIterator(nested_empty)) == expected_nested_empty

if __name__ == '__main__':
    test_1()
