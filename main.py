class Decorator:
    def __init__(self, component):
        self.component = component

    def operation(self):
        self.component.operation()

class ConcreteComponent:
    def operation(self):
        print("ConcreteComponent is working")

class ConcreteDecoratorA(Decorator):
    def operation(self):
        print("ConcreteDecoratorA is working before")
        self.component.operation()
        print("ConcreteDecoratorA is working after")

class ConcreteDecoratorB(Decorator):
    def operation(self):
        print("ConcreteDecoratorB is working before")
        self.component.operation()
        print("ConcreteDecoratorB is working after")

class Client:
    def __init__(self):
        self.component = ConcreteComponent()

    def set_decorator(self, decorator):
        self.component = decorator(self.component)

    def run(self):
        self.component.operation()

client = Client()
client.set_decorator(ConcreteDecoratorA)
client.set_decorator(ConcreteDecoratorB)
client.run()

class DecoratorPattern:
    def __init__(self):
        self.decorators = []

    def add_decorator(self, decorator):
        self.decorators.append(decorator)

    def remove_decorator(self, decorator):
        self.decorators.remove(decorator)

    def get_decorators(self):
        return self.decorators

class BaseDecorator:
    def __init__(self, name):
        self.name = name

    def operation(self):
        print(self.name)

class ConcreteDecorator1(BaseDecorator):
    def __init__(self, name):
        super().__init__(name)

    def operation(self):
        super().operation()
        print("ConcreteDecorator1 is working")

class ConcreteDecorator2(BaseDecorator):
    def __init__(self, name):
        super().__init__(name)

    def operation(self):
        super().operation()
        print("ConcreteDecorator2 is working")

decorator_pattern = DecoratorPattern()
decorator1 = ConcreteDecorator1("Decorator1")
decorator2 = ConcreteDecorator2("Decorator2")

decorator_pattern.add_decorator(decorator1)
decorator_pattern.add_decorator(decorator2)

for decorator in decorator_pattern.get_decorators():
    decorator.operation()

decorator_pattern.remove_decorator(decorator1)

for decorator in decorator_pattern.get_decorators():
    decorator.operation()