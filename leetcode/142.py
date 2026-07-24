from typing import Optional
#Definition for singly-linked list.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = head
        fast = head
        # 快慢指针
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                pointer1 = slow
                pointer2 = head
                while pointer1 != pointer2:
                    pointer1 = pointer1.next
                    pointer2 = pointer2.next
                return pointer1 


        