#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as  plt


# In[2]:


df= pd.read_csv("BigBasket_Products.csv")


# In[3]:


df


# In[4]:


df.head(12)


# In[5]:


df.describe()


# In[6]:


df.info()


# In[7]:


df.groupby('category')['sale_price'].sum().sort_values(ascending = False)


# In[8]:


df.market_price.sum()


# In[9]:


df.sale_price.sum()


# In[10]:


df.isnull().sum()


# In[11]:


df.sale_price.max()


# In[12]:


df.sale_price.min()


# In[13]:


df[df.sale_price == df.sale_price.max()]


# In[14]:


df[df.sale_price == df.sale_price.min()]


# In[15]:


df[df.sale_price > 15000]


# In[16]:


# df.loc[df['sale_price'] > 15000, 'sale_price'] = df['market_price']


# In[17]:


df.sale_price = np.where(df.sale_price> 15000, df.market_price, df.sale_price)


# In[18]:


df[df.sale_price > 15000]


# In[19]:


df[df.sale_price == df.sale_price.max()]


# In[20]:


df.info()


# In[21]:


df.category.unique()


# In[22]:


df.category.nunique()


# In[23]:


df.brand.unique()


# In[24]:


df.brand.nunique()


# In[25]:


df.sub_category.unique()


# In[26]:


df.sub_category.nunique()


# # Data Cleaning

# In[28]:


import pandas as pd

# Step 2: Calculate the discount percentage
df['discount_percentage'] = ((df['market_price'] - df['sale_price']) / df['market_price']) * 100

# Step 3: Round the percentage for better readability
df['discount_percentage'] = df['discount_percentage'].round(2)

# Step 4: Display the data with discount percentages
df[['product', 'market_price', 'sale_price', 'discount_percentage']]



# In[ ]:





# In[ ]:





# In[29]:


df.head()


# In[30]:


df.info()


# In[31]:


df.isnull().sum()


# In[32]:


# Check skewness of the rating column
skewness = df['rating'].skew()
print(f"Skewness: {skewness}")


# In[33]:


# Histogram for rating column
df['rating'].hist(bins=20, color='skyblue')
plt.title('Distribution of Ratings')
plt.xlabel('Rating')
plt.ylabel('Frequency')
plt.show()

# Density plot (smooth version of histogram)
df['rating'].plot(kind='density', color='skyblue')
plt.title('Density Plot of Ratings')
plt.xlabel('Rating')
plt.show()


# In[34]:


# fill the rataing column with median because data in left skewd not normally distributed
df['rating'].fillna(df['rating'].median(), inplace= True)


# In[35]:


# now fill the description column

df['description'].fillna('No Description', inplace = True)


# In[36]:


df.dropna(inplace = True)


# In[37]:


df.isnull().sum()


# In[38]:


category_counts = df['category'].value_counts().head(10)


# In[39]:


# Bar Chart: Show the top 10 categories by the number of products.
plt.bar(category_counts.index, category_counts.values)
plt.title('Top 10 Categories')
plt.xlabel('Category')
plt.ylabel('Number of Products')
plt.xticks(rotation = 90)
plt.show()


# In[40]:


type_counts = df['type'].value_counts().head(5)


# In[41]:


# Pie Chart: Show the distribution of product types
explode =(0.1, 0.07, 0.08, 0.07, 0.06)
plt.pie(type_counts.values, labels=type_counts.index, autopct ='%1.2f%%', shadow = True, explode = explode)
plt.title('Product Type Distribution', color ='Blue', family ='Serif')
plt.show()


# In[42]:


df


# In[43]:


plt.scatter(y ='sale_price', x= 'market_price', data= df)

plt.xlabel('Market Price')
plt.ylabel('Sale Price')
plt.title('Sale Price vs Market Price Trend')

plt.show()


# In[44]:


df.info()


# In[45]:


# Find the top 10 brands with the highest average discount percentage:
top_5_brands =df.groupby('brand')['discount_percentage'].mean().sort_values(ascending = False).head(10)
print(top_5_brands)


# In[46]:


plt.barh(top_5_brands.index, top_5_brands.values, color = 'skyblue')


# In[47]:


df.head()


# In[48]:


max_rating = df['rating'].max()
print(max_rating)


# In[49]:


# # 1. Find the Product with the Maximum Rating
#This will give you all the rows where the rating equals the maximum rating.

top_rated_product = df[df['rating'] == max_rating]
top_rated_product


# In[50]:


# 2. Show Only the Product Names

top_rated_product['product']


# In[ ]:


# 3. Compare the Maximum Rating with the Average Rating


get_ipython().system('jupyter nbconvert --to script Project_big_data.ipynb')


# In[ ]:




