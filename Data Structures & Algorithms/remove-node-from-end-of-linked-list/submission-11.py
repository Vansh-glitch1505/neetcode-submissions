class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = head
        length = 0

        while curr != None:
            length += 1
            curr = curr.next

        if n == length:
            return head.next

        removal = length - n - 1

        pointer = 0
        curr = head

        while pointer != removal:
            curr = curr.next
            pointer += 1

        curr.next = curr.next.next

        return head