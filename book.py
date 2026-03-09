class Book:

    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def get_info(self):
        
        return f"{self.title} by {self.author}, Price: {self.price}"

    def apply_discount(self, discount):
       
        if 0 < discount < 1:
            self.price = self.price * (1 - discount)
        return self.price