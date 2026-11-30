class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.customer = 0
        self.discount = (100 - discount) / 100
        self.products = dict(zip(products, prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer += 1
        discount = self.discount if self.customer % self.n == 0 else 1
        return discount * sum(self.products[id] * count for id, count in zip(product, amount))


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
