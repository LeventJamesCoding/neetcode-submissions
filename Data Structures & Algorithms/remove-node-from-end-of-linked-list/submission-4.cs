/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     public int val;
 *     public ListNode next;
 *     public ListNode(int val=0, ListNode next=null) {
 *         this.val = val;
 *         this.next = next;
 *     }
 * }
 */

public class Solution {
    public ListNode RemoveNthFromEnd(ListNode head, int n) {
        int length = 0;

        for (ListNode ptr = head; ptr != null; ptr = ptr.next){
            length++;
        }

        int target = length - n;

        ListNode dummy = new ListNode(0, head);
        ListNode curr = dummy;

        for (int i = 0; i < target; i++){
            curr = curr.next;
        }

        curr.next = curr.next.next;

        return dummy.next;
    }
}