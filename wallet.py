class Wallet:
    def __init__(self, balance):
        self.balance = balance

    def set_balance(self, val):
        self.balance = self.balance + val

    def get_balance(self):
        return self.balance

    def remove_balance(self, val):
        self.balance = self.balance - val
        
    def test_increasebalance_existing():
        obj = Wallet(500)
        obj.increase_balance()
        assert obj.get_balance() == 1500
