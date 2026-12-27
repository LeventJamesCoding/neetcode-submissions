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
    public void ReorderList(ListNode head) {
        int n = 0;
        for (ListNode p = head; p != null; p = p.next) n++;

        Queue<ListNode> firstHalf = new Queue<ListNode>();
        Stack<ListNode> secondHalf = new Stack<ListNode>();

        ListNode ptr = head;
        for (int i = 0; ptr != null; i++) {
            if (i < (n + 1) / 2) {
                firstHalf.Enqueue(ptr);
            } else {
                secondHalf.Push(ptr);
            }
            ptr = ptr.next;
        }

        ListNode res = new ListNode();
        while (secondHalf.Count != 0) {
            res.next = firstHalf.Dequeue();
            res.next.next = secondHalf.Pop();
            res = res.next.next;
        }

        if (firstHalf.Count != 0) {
            res.next = firstHalf.Dequeue();
            res = res.next;
        }

        res.next = null;
    }
}