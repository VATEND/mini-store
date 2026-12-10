class Product:
    ID = 1
    products = []
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.id = Product.ID
        self.quantity = quantity
        Product.products.append(self)
        Product.ID += 1

    def __repr__(self):
        return f'{self.name}'

    @classmethod
    def add_product(cls, name, price, quantity, **kwargs):
        return cls(name, price, quantity, kwargs)

    @classmethod
    def show_product(cls):
        if Product.products:
            for product in Product.products:
                print(f'[{product.name:^15}]\tprice: {product.price:<12,} | quantity: {product.quantity}')
        else:
            print('There are no products!')


class Food(Product):
    def __init__(self, name, price, quantity, exp):
        super().__init__(name, price, quantity)
        self.exp = exp


class Electronic(Product):
    def __init__(self, name, price, quantity, guarantee):
        super().__init__(name, price, quantity)
        self.guarantee = guarantee


class Customer:
    ID = 1124
    def __init__(self, name, order: Order=None) -> None:
        self.name = name
        self.order = order
        self.id = Customer.ID
        Customer.ID += 13


class ShoppingCart:
    price = 0
    def __init__(self, product: Product, quantity):
        self.product = product
        self.quantity = quantity
        self.total_price = product.price * quantity
        ShoppingCart.price += self.total_price
        product.quantity -= quantity
        self.products = {product: {'Product price': f'{product.price:,}', 'Quantity': quantity, 'Total price': self.total_price}}

    @property
    def final_price(self):
        return f'{ShoppingCart.price:,}'


class Order:
    ord_num = 1
    shopping_carts = []
    def __init__(self, cart: ShoppingCart) -> None:
        self.ord_num = Order.ord_num
        self.cart = cart
        self.final_price = cart.final_price
        Order.shopping_carts.append(self.cart.products)
        Order.ord_num += 1

    def show_cart(self):
        print('=' * 50)
        for carts in Order.shopping_carts:
            for key, value in carts.items():
                print(f'{key}\t| Product price: {value["Product price"]} | Quantity: {value["Quantity"]:<3} | Total price: {value["Total price"]:,}')
                print('-' * 40)
        print(f'Total price: {self.final_price}')
        print('=' * 50)


def manage_product(cat, name, price, quantity, exp=None, guarantee=None):
    product = None
    if cat == 'food':
        product = Food.add_product(name, price, quantity, exp=exp)
    elif cat == 'electronic':
        product = Electronic.add_product(name, price, quantity, guarantee=guarantee)
    return product


def search_product(name):
    for product in Product.products:
        if product.name == name:
            print(f'[{product.name}]\tprice: {product.price} | quantity: {product.quantity}')
        else:
            print('Not found!')

def shopping(product_name, quantity):
    my_product = None
    enough_products = True
    for product in Product.products:
        if product_name == product.name:
            my_product = product
    if my_product:
        if quantity <= my_product.quantity:
            shopping_cart = ShoppingCart(my_product, quantity)
            order = Order(shopping_cart)
            print(f'{product_name} was successfully added to the shopping cart.')
            return order
        else:
            print('There isn\'t enough products!')
            return None
    else:
        print(f'{product_name} does not exist in the products.')
        return None

def seller():
    cats = ('food', 'electronic')
    while True:
        print('Please enter the category or enter exit: (food, electronic)')
        cat = input('>>> ')
        if cat == 'exit':
            break
        elif not cat in cats:
            print('Invalid category!\n')
            continue
        name = input('Enter product name: ')
        price = int(input('Enter product price: '))
        quantity = int(input('Enter quantity: '))
        if cat == 'food':
            exp = int(input('Enter product exp: '))
            Food.add_product(name, price, quantity, exp=exp)
        elif cat == 'electronic':
            guarantee = int(input('Enter product guarantee: '))
            Electronic.add_product(name, price, quantity, guarantee=guarantee)


def customer():
    name = input('Enter your name: ')
    my_customer = Customer(name)
    print(f'Dear [ {name} ] we are glad to choose our store for shopping.\n')
    while True:
        print('Please enter your action:\n1. See product\n2. Buy product\n3. Show cart\n4. Pay\n5. Exit')
        ch = int(input('>>> '))
        match ch:
            case 1:
                Product.show_product()
            case 2:
                if not Product.products:
                    print('There isn\'t any product for shopping!')
                    continue
                try:
                    product = input('Enter product name: ')
                    quantity = int(input('Enter quantity: '))
                    my_customer.order = shopping(product, quantity)
                except Exception as e:
                    print('Invalid input!\n')
            case 3:
                try:
                   my_customer.order.show_cart()
                except AttributeError:
                   print('There isn\'t any product in your shopping cart!')
            case 4:
                my_customer.order.show_cart()
                print('Are you sure to pay this shopping cart(y/n)?')
                ch = input('>>> ')
                if 'y' in ch.lower():
                    print('Paid! GoodBye!')
                    del my_customer
                    break
                else:
                    continue
            case 5:
                print('Thank you for your choose us!')
                break


def main():
    print('=' * 5, 'Welcome to the store manager!', '=' * 5)
    while True:
        char = int(input('Which one:\n1. Seller\n2. Customer\n>>> '))
        if char == 1:
            seller()
        elif char == 2:
            customer()

if __name__ == '__main__':
    main()

