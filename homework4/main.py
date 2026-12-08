#Самостійна робота №4
#Дисципліна:** Алгоритмізація та основи програмування
#Виконав:** студент групи Б2F501ЗОН26 213з Honcharenko Oleh

class Node:
    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._length = 0

    def append(self, data):
        new_node = Node(data)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._length += 1

    def prepend(self, data):
        new_node = Node(data, self.head)
        self.head = new_node
        if self.tail is None:
            self.tail = new_node
        self._length += 1

    def pop_first(self):
        if self.head is None:
            raise IndexError("pop_first from empty LinkedList")
        removed_node = self.head
        self.head = removed_node.next
        removed_node.next = None
        self._length -= 1
        if self._length == 0:
            self.tail = None
        return removed_node.data

    def pop(self):
        if self.head is None:
            raise IndexError("pop from empty LinkedList")
        if self.head is self.tail:
            value = self.head.data
            self.head = None
            self.tail = None
            self._length = 0
            return value

        current = self.head
        while current.next is not self.tail:
            current = current.next
        value = self.tail.data
        current.next = None
        self.tail = current
        self._length -= 1
        return value

    def to_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    def __len__(self):
        return self._length

    def __str__(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.data))
            current = current.next
        return " -> ".join(parts)


if __name__ == "__main__":
    linked_list = LinkedList()
    linked_list.append(10)
    linked_list.append(20)
    linked_list.pop_first()
    linked_list.prepend(5)
    linked_list.append(40)
    linked_list.pop()
    print(f"Linked list: {linked_list}")
