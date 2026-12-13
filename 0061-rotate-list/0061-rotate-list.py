# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def rotateRight(self, head, k):
        if head is None or head.next is None:
            return head
        cur=head
        size=0
        while cur is not None:
            size+=1
            cur=cur.next
        n=k%size
        for _ in range(n):
            cur=head
            while cur.next.next is not None:
                cur=cur.next
            tail=cur
            rot=tail.next
            tail.next=None
            rot.next=head
            head=rot
        return head