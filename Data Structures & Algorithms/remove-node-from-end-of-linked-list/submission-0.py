# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: ListNode, n_inverse: int) -> Optional[ListNode]:
        
        length = 1
        node = head
        while node.next:
            length += 1
            node = node.next
        


        def assign(node, i):
            if node is None:
                return None
            if i == 0:  # Skip one
                return assign(node.next, i - 1)
            else:  # Assign
                node.next = assign(node.next, i - 1)
                return node

        return assign(head, length - n_inverse)

        # 1, 2, 3, 4
        # n = 2
        # i = 2
        # 1-> ()
        # node=2, i = 1
        # 1-> (2 -> ())
        # node=3, i = 0
        # 1-> (2 -> (4 -> None))

