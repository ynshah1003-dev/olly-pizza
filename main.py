class Pizza:

  def __init__(self,size,toppings,cheese):
    self.size = size
    self.toppings = toppings
    self.cheese = cheese

  def price(self):
    self.cost = 0
    if self.size == 'small':
      self.cost += 50
    elif self.size == 'medium':
      self.size += 100
    else:
      self.size += 200
    topping_price_20 = ['corn','tomato','onion','capsicum']
    topping_price_50 = ['mushroom','olives','brocoli']
    for topping in sel.toppings:
      if topping in topping_price_20:
        self.cost =+ 20
      else:
        self.cost += 50

# for cheese
    self.cost += 50 * len(self.cheese)
    return self.cost

class Order:

  def __init__(self,name,customerid):
    self.name = name
    self.customerid = customerid
  def order(self,n):
    """n is the no. of pizza to order"""
    self.pizzas = []
    for i in range(n):
      toppings = []
      cheese = []
      print('Customer pizza', i+1)
      size = input('select size: small, medium, large:')
      t = int(input("how many toppings?"))
      # take input for toppings
      print("available types of cheese: cheddar, mozzarella, parmigiano, feta")
      t = int(input("how many types of cheese do u want?"))
      for i in range(t):
        cheese.append(input("Enter cheese:"))
      print("available toppings: corn, tomato, onion, capsicum, mushroom, olives]
      for i in range(t):
        toppings.append(input("enter toppings:"))
      self.pizzas.append(Pizza(size,toppings,cheese))

  def bill(self):
    self.tootal = 0
    count = 1
    for p in self.pizzas:
      print("Pizza", count)
      print(p.size, p.toppings, p.cheese)
      self.total += p.price()
      count += 1
      print('Total bill amount:', self.total)
    print('Total bill amount:', self.total)
order1 = Order('Jyovita', 1)
order1.order(2)
order1.bill()
