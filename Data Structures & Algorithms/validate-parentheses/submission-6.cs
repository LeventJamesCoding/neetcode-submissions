
public class Solution
{
    public bool IsValid(string s)
    {
        Stack<char> stk = new Stack<char>();
        Dictionary<char, char> dict = new Dictionary<char, char>(){
            {']', '['},
            {')', '('},
            {'}', '{'}
        };

        bool IsOpen(char c){
            return !dict.ContainsKey(c);
        }

        foreach (char c in s){
            if (IsOpen(c)){
                stk.Push(c);
            }
            else{
                if (stk.Count == 0){
                    return false;
                }

                if (stk.Peek() != dict[c]){
                    return false;
                }
                else{
                    stk.Pop();
                }
            }
        }

        return stk.Count == 0;
    }
}
