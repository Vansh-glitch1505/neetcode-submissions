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

        curr_max = currP.val  # ERROR: You used -inf.
                              # Since we start checking from currP.next,
                              # the first node must be our initial maximum.

        while currP.next:
            if currP.next.val >= curr_max:  # ERROR: You used >.
                                            # Use >= because equal values
                                            # must also be retained.
                curr_max = currP.next.val
                currP = currP.next
            else:
                currP.next = currP.next.next  # ERROR: You wrote currP.next = currP.next.
                                              # That doesn't delete anything.
                                              # Skip the node using its next.next.

        return reverse(headP)