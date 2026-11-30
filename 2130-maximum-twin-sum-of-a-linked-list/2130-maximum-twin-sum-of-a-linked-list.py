# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def pairSum(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: int
        """
        # finding the middle portion 
        fast = slow = head 

        while fast is not None and fast.next is not None : 
            fast = fast.next.next 
            slow = slow.next 

        # reversing the second half of the linked list 
        reverse = slow 
        prev = None 
        while reverse is not None : 
            next_node = reverse.next  
            reverse.next = prev
            prev = reverse
            reverse = next_node
        
        res = float("-inf")  
        curr = head 
        while curr is not None and prev is not None : 
            res = max(res , curr.val + prev.val) 
            curr = curr.next 
            prev = prev.next 
        return res 
        