class BankAccount:
    """银行账户：演示封装、类属性与特殊方法。"""

    bank_name = "AI 学习银行"   # 类属性，所有实例共享
    interest_rate = 0.02

    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self.__balance = balance   # 双下划线开头：私有属性，外部不能直接改

    @property
    def balance(self) -> float:
        """只读属性，外部用 acc.balance 访问，不能直接赋值。"""
        return self.__balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("存款金额必须大于 0")
        self.__balance += amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("取款金额必须大于 0")
        if amount > self.__balance:
            raise ValueError("余额不足")
        self.__balance -= amount

    def __str__(self) -> str:
        """给用户看的字符串，print() 时调用。"""
        return f"{self.owner} 的账户余额：{self.__balance:.2f} 元"

    def __repr__(self) -> str:
        """给开发者看的字符串，调试时用。"""
        return f"BankAccount(owner={self.owner!r}, balance={self.__balance!r})"


if __name__ == "__main__":
    acc = BankAccount("小秋", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    print(acc)              # 触发 __str__
    print(repr(acc))        # 触发 __repr__
    print("类属性:", BankAccount.bank_name)
    print("只读余额:", acc.balance)

    # 外部直接改私有属性会报错
    try:
        acc.balance = 99999
    except AttributeError as e:
        print("改余额失败:", e)

    try:
        acc.withdraw(99999)
    except ValueError as e:
        print("取款失败:", e)
