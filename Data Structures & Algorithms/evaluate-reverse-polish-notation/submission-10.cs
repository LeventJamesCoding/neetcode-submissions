public class Solution {
    public int EvalRPN(string[] tokens) {
        HashSet<string> operators = new HashSet<string>(){"+", "-", "*", "/"};
        Stack<int> stk = new Stack<int>();
        foreach(string element in tokens){
            if (operators.Contains(element)){
                int secondOp = stk.Pop();
                int firstOp = stk.Pop();

                if (element == "+"){
                    stk.Push(firstOp+secondOp);
                }
                else if (element == "-"){
                    stk.Push(firstOp-secondOp);
                }
                else if (element == "*"){
                    stk.Push(firstOp*secondOp);
                }
                else if (element == "/"){
                    stk.Push(firstOp/secondOp);
                }
            }else{
                stk.Push(int.Parse(element));
            }
        }
        return stk.Peek();
    }
}
