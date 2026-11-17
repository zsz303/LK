'''
21. 合并两个有序链表
'''
'''
给你两个升序链表，合并这两个链表并返回合并后的链表。
合并后的链表是通过拼接给定的两个链表的所有节点组成的。

'''
from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy= ListNode()
        current=dummy
        while list1!=None and list2!=None:
            if list1.val<=list2.val:
                current.next=list1
                list1=list1.next
                current=current.next
            else:
                current.next=list2
                list2=list2.next
                current=current.next

        if list1!=None:
            current.next=list1
        else:
            current.next=list2

        return dummy.next

if __name__ == '__main__':
    s=Solution()
    list1=ListNode(1,ListNode(2,ListNode(4)))
    list2=ListNode(1,ListNode(3,ListNode(4)))
    list3=s.mergeTwoLists(list1,list2)
    while list3!=None:
        print(list3.val)
        list3=list3.next

    
    