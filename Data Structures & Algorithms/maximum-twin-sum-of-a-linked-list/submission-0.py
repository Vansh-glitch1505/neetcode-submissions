# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        arr = []
        curr = head
        maxSum = curr.val
        while curr != None:
            arr.append(curr.val)
            curr = curr.next

        l = 0
        r = len(arr) - 1

        while l <= r:
            total = arr[l] + arr[r]
            maxSum = max(maxSum, total)
            l += 1
            r -= 1
        
        return maxSum