# _*_coding : utf-8 _*_
# @Time : 2026/12/10 14:42
# @Auther : 谢启超
# @File : 01_bank_account_test
# @Project : ai-app
class BlankAccount:
    bank_name = "Ai 学习银行"
    interest_rate = 0.02

    # 构造函数
    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self.__balance = balance  # 双下划线开头：私有属性，外部不能直接改

    @property  # 把一个“方法”伪装成“属性”，让外部代码可以像读取普通变量一样去读取它，同时保护底层数据不被随意修改
    def balance(self) -> float:
        return self.__balance

    # 普通函数 存款
    def deposit(self, amount:float):
        if amount <= 0:
            raise ValueError("存款金额必须大于0")
        self.__balance += amount

    # 取款
    def withdraw(self, amount:float):
        if amount <= 0:
            raise ValueError("取款金额必须大于0")
        elif amount > self.__balance:
            raise ValueError("余额不足")
        self.__balance -= amount

    def __str__(self) -> str:
        """给用户看的字符串，print() 时调用。"""
        return f"{self.owner}的账户余额{self.__balance:.2f}"

    def __repr__(self) -> str:
        """给开发者看的字符串，调试时用。"""
        # !r:在格式化这个变量之前，先对它调用内置的 repr() 函数。
        # repr()表示精确还原出原对象的字符串。
        return f"BlankAccount(owner={self.owner!r}, balance={self.__balance!r})"


if __name__ == "__main__":
    ac = BlankAccount("小秋", 5000)
    ac.deposit(3000)
    ac.withdraw(1000)
    print(ac)
    print(repr(ac))
    print("类属性：", BlankAccount.bank_name)
    print("只读余额:", ac.balance)

    # 外部直接改私有属性会报错
    try:
        ac.balance = 9999
    except AttributeError as e:
        print("改余额失败：", e)

    try:
        ac.withdraw(99999)
    except ValueError as e:
        print("取款失败:", e)