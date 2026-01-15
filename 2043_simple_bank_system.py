# trivial, how is this a medium???
#
# python member variable initialization syntax
# python member function parameters and invocation

class Bank:

    def __init__(self, balance: List[int]):
        self.balances = balance
        

    def transfer(self, account1: int, account2: int, money: int) -> bool:
        if not self.verify_accounts([account1, account2]):
            return False

        if self.balances[account1 - 1] >= money:
            self.balances[account1 - 1] -= money
            self.balances[account2 - 1] += money
            return True
        return False

    def deposit(self, account: int, money: int) -> bool:
        if not self.verify_accounts([account]):
            return False
        
        self.balances[account - 1] += money
        return True

    def withdraw(self, account: int, money: int) -> bool:
        if not self.verify_accounts([account]):
            return False
        
        if self.balances[account - 1] < money:
            return False
        
        self.balances[account - 1] -= money
        return True

    def verify_accounts(self, accounts: List[int]) -> bool:
        for account in accounts:
            if account < 1 or account > len(self.balances):
                return False
        return True


# Your Bank object will be instantiated and called as such:
# obj = Bank(balance)
# param_1 = obj.transfer(account1,account2,money)
# param_2 = obj.deposit(account,money)
# param_3 = obj.withdraw(account,money)
