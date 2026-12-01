from abc import ABC, abstractmethod


class Coffee(ABC):
    @abstractmethod
    def cost(self) -> int:
        pass

    @abstractmethod
    def description(self) -> str:
        pass


class BasicCoffee(Coffee):
    def cost(self) -> int:
        return 50

    def description(self) -> str:
        return "Basic Coffee"


class CoffeeDecorator(Coffee):
    def __init__(self, coffee: Coffee) -> None:
        self._coffee = coffee

    def cost(self) -> int:
        return self._coffee.cost()

    def description(self) -> str:
        return self._coffee.description()


class MilkDecorator(CoffeeDecorator):
    def cost(self) -> int:
        return self._coffee.cost() + 10

    def description(self) -> str:
        return f"{self._coffee.description()}, Milk added cost= {self.cost()}"


class SugarDecorator(CoffeeDecorator):
    def cost(self) -> int:
        return self._coffee.cost() + 5

    def description(self) -> str:
        return f"{self._coffee.description()}, Sugar added, cost= {self.cost()}"


if __name__ == "__main__":
    coffee: Coffee = BasicCoffee()
    coffee = MilkDecorator(coffee)
    coffee = SugarDecorator(coffee)

    print(coffee.description())  # Basic Coffee, Milk, Sugar #dfs
    print(coffee.cost())         # 65