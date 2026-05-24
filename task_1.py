class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def to_list(self):
        result = []
        current = self.head

        while current:
            result.append(current.data)
            current = current.next

        return result


def reverse_list(head):
    previous = None
    current = head

    while current:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node

    return previous


def sorted_merge(left, right):
    dummy = Node(0)
    tail = dummy

    while left and right:
        if left.data <= right.data:
            tail.next = left
            left = left.next
        else:
            tail.next = right
            right = right.next
        tail = tail.next

    tail.next = left if left else right
    return dummy.next


def split_list(head):
    if head is None or head.next is None:
        return head, None

    slow = head
    fast = head.next

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    middle = slow.next
    slow.next = None
    return head, middle


def merge_sort(head):
    if head is None or head.next is None:
        return head

    left, right = split_list(head)
    left = merge_sort(left)
    right = merge_sort(right)

    return sorted_merge(left, right)


def build_list(values):
    linked_list = LinkedList()
    for value in values:
        linked_list.append(value)
    return linked_list


if __name__ == "__main__":
    linked_list = build_list([7, 2, 9, 1, 5])
    print("Початковий список:", linked_list.to_list())

    linked_list.head = reverse_list(linked_list.head)
    print("Після реверсу:", linked_list.to_list())

    linked_list.head = merge_sort(linked_list.head)
    print("Після сортування:", linked_list.to_list())

    first = build_list([1, 3, 8])
    second = build_list([2, 4, 7])
    merged = LinkedList()
    merged.head = sorted_merge(first.head, second.head)
    print("Об'єднаний список:", merged.to_list())

