import matplotlib.pyplot as plt

days = [1, 2, 3, 4, 5]
website_views = [120, 240, 190, 310, 400]
conversion= [5,12, 8, 25, 15]
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
axes[0].plot(days, website_views, marker='s', color='blue')
axes[0].set_title('daily web traffic')
axes[0].set_xlabel('days')
axes[0].set_ylabel('page views')
axes[0].grid(True)

axes[1].bar(days, conversion, color='purple')
axes[1].set_title('daily completed conversion')
axes[1].set_xlabel('days')
axes[1].set_ylabel('goal completion')
axes[1].grid(True)

plt.tight_layout()
plt.show()