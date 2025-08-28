#!/usr/bin/env python
# coding: utf-8

# In[60]:


import pandas as pd
df = pd.read_csv("proj5_timeseries.csv")
df.tail()


# In[61]:


df.columns = [col.lower() for col in df.columns]
import re
df.columns = [re.sub('[^a-z]','_',col) for col in df.columns]


# In[62]:


df.dtypes
df.iloc[2052]


# In[63]:


df.iloc[:,0] = pd.to_datetime(df.iloc[:,0],format='mixed')


# In[64]:


df.iloc[2052]


# In[65]:


df.set_index(df.columns[0],inplace=True)
import json
with open("proj5_params.json",encoding='utf-8') as file:
    params = json.load(file)


# In[66]:


org_f = params['original_frequency']
df = df.asfreq(org_f)
df.to_pickle("proj5_ex01.pkl")
df.head()


# In[67]:


targ_f = params['target_frequency']
df_W = df.asfreq(targ_f)
df_W.to_pickle("proj5_ex02.pkl")


# In[68]:


df_W.head()


# In[69]:


down_periods = params['downsample_periods']
down_units = params['downsample_units']
print(down_periods,down_units)

print(str(down_periods) + down_units)


# In[70]:


df_down =df.resample(str(down_periods) + down_units).sum(min_count=down_periods)


# In[79]:


df_down.to_pickle('proj5_ex03.pkl')


# In[72]:


up_periods = params['upsample_periods']
up_units = params['upsample_units']
print(params['interpolation'])
print(params['interpolation_order'])
df_up = df.resample(str(up_periods)+up_units).interpolate(params['interpolation'], order=params['interpolation_order'])


# In[73]:


# df['2017-07-01':'2017-07-07']['consumption_wh_'].plot()
# df_up['2017-07-01':'2017-07-07']['consumption_wh_'].plot()


# In[73]:





# In[73]:





# In[74]:


print(params["original_frequency"])

scaler = pd.Timedelta(str(up_periods)+up_units) / pd.Timedelta(1,params["original_frequency"])
df_up = df_up * scaler


# In[77]:


df_up.to_pickle('proj5_ex04.pkl')


# In[ ]:




