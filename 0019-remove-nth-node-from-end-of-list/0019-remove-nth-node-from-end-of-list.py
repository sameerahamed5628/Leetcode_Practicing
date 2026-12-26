# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        dummy=ListNode(0,head)
        cur=dummy
        count=0
        while cur is not None:
            count+=1
            cur=cur.next
        x=count-n
        cur=dummy
        for _ in range(x-1):
            cur=cur.next
        cur.next=cur.next.next
        return dummy.next
