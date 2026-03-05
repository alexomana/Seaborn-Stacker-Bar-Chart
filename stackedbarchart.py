import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Example data simulation
np.random.seed(42)
companies = [f'Company {i}' for i in range(1, 23)]
products = ['Product A', 'Product B', 'Product C', 'Product D', 'Product E']

# Define subcategories for Product A
product_a_subcategories = ['Product A1', 'Product A2', 'Product A3']

# Create a DataFrame with some companies offering products, including subcategories for Product A
data = pd.DataFrame({
    'Company': np.random.choice(companies, size=100),
    'Product': np.random.choice(products + product_a_subcategories, size=100)  # Include subcategories in Product A
})

# Group the data to count occurrences of each product and subcategories
product_counts = data['Product'].value_counts()

# Extract counts for Product A subcategories
product_a_counts = product_counts[product_a_subcategories]

# Extract counts for other products (excluding Product A subcategories)
other_products_counts = product_counts[[p for p in products if p != 'Product A']]

# Start plotting
plt.figure(figsize=(10, 6))

# Plot subcategories of Product A as a stacked bar
plt.bar('Product A', product_a_counts['Product A1'], label='Product A1', color='#440154')
plt.bar('Product A', product_a_counts['Product A2'], bottom=product_a_counts['Product A1'], label='Product A2', color='#31688E')
plt.bar('Product A', product_a_counts['Product A3'], bottom=product_a_counts['Product A1'] + product_a_counts['Product A2'], label='Product A3', color='#35B779')

# Plot separate bars for other products
plt.bar('Product B', other_products_counts['Product B'], color='#FDE725', label='Product B')
plt.bar('Product C', other_products_counts['Product C'], color='#FDC086', label='Product C')
plt.bar('Product D', other_products_counts['Product D'], color='#FF7F0E', label='Product D')
plt.bar('Product E', other_products_counts['Product E'], color='#2CA02C', label='Product E')

# Customize and display
plt.title('Stacked Bar for Product A Subcategories and Separate Bars for Other Products')
plt.ylabel('Count')
plt.xlabel('Product')
plt.xticks(rotation=0)
plt.legend(title='Products and Subcategories')
plt.tight_layout()

# Show plot
plt.show()
