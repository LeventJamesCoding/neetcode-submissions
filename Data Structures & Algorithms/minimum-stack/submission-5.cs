
public class MinStack {
    Stack<int> stk;
    List<int> minimums;

    public MinStack() {
        stk = new Stack<int>();
        minimums = new List<int>();
    }

    public void Push(int val) {
        if (minimums.Count == 0 ||
            val <= minimums[minimums.Count - 1]) {
            minimums.Add(val);
        }

        stk.Push(val);
    }

    public void Pop() {
        if (stk.Peek() == minimums[minimums.Count - 1]) {
            minimums.RemoveAt(minimums.Count - 1);
        }

        stk.Pop();
    }

    public int Top() {
        return stk.Peek();
    }

    public int GetMin() {
        return minimums[minimums.Count - 1];
    }
}
