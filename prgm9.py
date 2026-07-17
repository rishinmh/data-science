import matplotlib.pyplot as plt
products = ['Product A', 'Product B', 'Product C', 'Product D']

inventory = [45, 88, 21, 63]
plt.figure(figsize=(8, 5))
plt.bar(products, inventory, color='teal', edgecolor='black', width=0.6)
plt.title('current stock inventory levels', fontsize=14)
plt.xlabel('Products catalog', fontsize=12)
plt.ylabel('Inventory available', fontsize=12)
plt.show()