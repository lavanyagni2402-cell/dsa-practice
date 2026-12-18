class Cashier:

    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.prices = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.count += 1
        total = 0

        for i in range(len(product)):
            total += self.prices[product[i]] * amount[i]

        if self.count % self.n == 0:
            total = total * (100 - self.discount) / 100

        return total