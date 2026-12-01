#!/usr/bin/env python
# coding: utf-8

# In[74]:


import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
sns.set_style("whitegrid")


# In[75]:


df = pd.read_csv("C:\\Users\Dell\\Downloads\\student-mat.csv")
df.head()


# In[76]:


print(df)


# In[77]:


print("Dataset Shape:", df.shape)


# In[78]:


df.head()


# In[79]:


df.info()


# In[80]:


df.describe()


# In[81]:


df.isnull().sum()


# In[82]:


sns.histplot(df["G3"])



# In[83]:


sns.boxplot(data=df, x='studytime', y='G3')


# In[84]:


sns.boxplot(data=df, x='sex', y='G3')



# In[85]:


sns.barplot(data=df, x='failures', y='G3')


# In[86]:


sns.scatterplot(data=df, x='absences', y='G3')



# In[87]:


sns.heatmap(df.corr(numeric_only=True))


# In[ ]:





# In[ ]:




