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
            best = float("inf")

            for coin in coins:
                count = change(amount - coin)

                if count != -1:
                    best = min(best, 1 + count)

            mem[amount] = best if best != float("inf") else -1
            return mem[amount]
        return change(amount)