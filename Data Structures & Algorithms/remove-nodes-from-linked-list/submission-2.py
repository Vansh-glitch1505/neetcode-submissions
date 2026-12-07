class Solution:
    def removeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def reverse(head):
            prev = None
            curr = head
            nxt = None

            while curr:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            return prev

        headP = reverse(head)
        currP = headP

        curr_max = currP.val  

        while currP.next:
            if currP.next.val >= curr_max:
                curr_max = currP.next.val
                currP = currP.next
            else:
                currP.next = currP.next.next  

        return reverse(headP)