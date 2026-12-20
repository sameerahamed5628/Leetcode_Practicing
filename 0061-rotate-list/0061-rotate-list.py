# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def rotateRight(self, head, k):
        if head is None or head.next is None:
            return head
        count=0
        cur=head
        while cur is not None:
            count+=1
            cur=cur.next
            
        k=k%count
        for _ in range(k):
            cur=head
            while cur.next is not None:
                prev=cur
                cur=cur.next
            rot=cur
            prev.next=None
            rot.next=head
            head=rot
        return head