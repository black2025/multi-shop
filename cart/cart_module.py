from product.models import Product

CART_SESSION_ID = 'cart'

class Cart():
    def __init__(self,  request):
        self.session = request.session
        cart = self.session.get(CART_SESSION_ID)
        if not cart:
            cart = self.session[CART_SESSION_ID] = {}
        self.cart = cart

    def __iter__(self):
        cart = self.cart.copy()

        for item in cart.values():
            product = Product.objects.get(id=int(item['id']))
            item['product'] = product
            item['total'] = int(item['price']) * int(item['quantity'])
            item['unique_id'] = self.unique_id_generator(product.id, item['size'], item['color'])
            yield item

    def unique_id_generator(self, id, size, color):
        result = f"{id}-{size}-{color}"
        return result

    def add(self, request, product, quantity, size, color):
        unique_id = self.unique_id_generator(product.id, size, color)
        quantity = int(quantity)


        if unique_id not in self.cart:
            self.cart[unique_id] = {
                'id': str(product.id),
                'size': size,
                'color': color,
                'quantity': quantity,
                'price': product.price,
            }
        else:
            self.cart[unique_id]['quantity'] += quantity
        self.save()


    def subtotal(self):
        cart = self.cart.values()
        subtotal = sum( int(item['price']) * int(item['quantity']) for item in cart)
        return subtotal

    def total(self):
        return self.subtotal() + 10

    def remove_cart(self):
        del self.session[CART_SESSION_ID]

    def remove(self, id):
        if id in self.cart:
            del self.cart[id]
            self.save()

    def save(self):
        self.session[CART_SESSION_ID] = self.cart
        self.session.modified = True