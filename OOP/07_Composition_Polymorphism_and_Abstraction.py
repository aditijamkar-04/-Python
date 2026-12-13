
# Practical OOP Concepts


# 1. Composition: Using One Class Inside Another Class

class Queue:
    class Queue_Implementation:
        def __init__(self):
            self.queue = []

        def enqueue(self, element):
            self.queue.append(element)
            return self.queue

        def dequeue(self):
            if self.isempty():
                return "Queue is empty. We cannot remove."

            self.queue.pop(0)
            return self.queue

        def isempty(self):
            return len(self.queue) == 0


class Using_Queue:
    def __init__(self, element):
        # Create an object of Queue_Implementation.
        self.q = Queue.Queue_Implementation()

        # Add the initial element.
        self.q.enqueue(element)


obj = Using_Queue(10)

print(obj.q.enqueue(20))
print(obj.q.dequeue())


# 2. Encapsulation: Shopping Cart

class ShoppingCart:
    def __init__(self):
        self.__items = {}

    def add_item(self, product, price):
        if price < 0:
            raise ValueError("Price cannot be negative!")

        self.__items[product] = price

    def remove_item(self, product):
        self.__items.pop(product, None)

    def calculate_total(self, discount_percentage=0):
        total = sum(self.__items.values())

        return total * (1 - discount_percentage / 100)


# Usage

cart = ShoppingCart()

cart.add_item("Laptop", 1200)
cart.add_item("Mouse", 50)

# Private attribute:
# Direct access is not intended.
# cart.__items = {}

print(f"Total: ${cart.calculate_total(discount_percentage=10)}")


# 3. Polymorphism: Payment Processing

class StripePayment:
    def process_payment(self, amount):
        return f"Processing ${amount} securely via Stripe tokens."


class PayPalPayment:
    def process_payment(self, amount):
        return f"Redirecting user to PayPal to process ${amount}."


# The checkout function works with different payment objects.

def checkout(payment_processor, total_amount):
    print(payment_processor.process_payment(total_amount))


# Usage

user_choice_1 = StripePayment()
user_choice_2 = PayPalPayment()

checkout(user_choice_1, 99.99)
checkout(user_choice_2, 45.00)


# 4. Inheritance: Game Character

class Character:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def move(self):
        return f"{self.name} moves forward."


class Mage(Character):
    def __init__(self, name, health, mana):
        super().__init__(name, health)

        self.mana = mana

    def cast_spell(self):
        return f"{self.name} casts Fireball using {self.mana} mana!"


# Usage

gandalf = Mage("Gandalf", 100, 50)

print(gandalf.move())
print(gandalf.cast_spell())


# 5. Abstraction Using Abstract Base Class

from abc import ABC, abstractmethod


class NotificationSender(ABC):

    @abstractmethod
    def send(self, recipient, message):
        pass


class EmailNotification(NotificationSender):
    def send(self, recipient, message):
        return f"Email sent to {recipient}: {message}"


class SMSNotification(NotificationSender):
    def send(self, recipient, message):
        return f"SMS text sent to {recipient}: {message}"


# Usage

email = EmailNotification()
sms = SMSNotification()

print(email.send("user@example.com", "Hello!"))
print(sms.send("9876543210", "Hello!"))

# A subclass that does not implement send()
# cannot be instantiated because send() is abstract.
