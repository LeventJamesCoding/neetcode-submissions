public class Solution {
    public int MaxProfit(int[] prices) {
        int max_profit = 0;
        int min = prices[0];

        for (int i = 1; i < prices.Length; i++){
            if (min > prices[i]){
                min = prices[i];
            }else{
                max_profit = Math.Max(max_profit, prices[i] - min);
            }
        }

        return max_profit;
    }
}