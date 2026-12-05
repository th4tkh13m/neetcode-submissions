class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        mem = {}
        def change(amount):

            if amount in mem:
                return mem[amount]
            if amount ==0:
                return 0
            if amount < 0:
                return -1
            result = []
            for coin in coins:
                best_count = change(amount - coin)
                if best_count != -1:
                    result.append(best_count)
                if result:
                    mem[amount] = 1 + min(result)
                else:
                    mem[amount] = -1
            return mem[amount]
        return change(amount)