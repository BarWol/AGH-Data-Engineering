#!/usr/bin/env python
# coding: utf-8

# In[1]:


import sqlite3
import pandas as pd
con = sqlite3.connect("proj6_readings.sqlite")
cur = con.cursor()
result = cur.execute("SELECT count(*) from readings;").fetchall()
df = pd.DataFrame(result)
df


# In[2]:


df = pd.read_sql("SELECT count(*) from readings;", con)
df


# In[13]:


# cur.execute("""
# CREATE INDEX detector_id ON readings (detector_id);
# """).fetchall()
# cur.execute("""
# CREATE INDEX starttime ON readings (starttime);
# """).fetchall()


# In[3]:


df = pd.read_sql("SELECT count(DISTINCT detector_id) from readings ;", con)


# In[4]:


df


# In[5]:


df.to_pickle("proj6_ex01_detector_no.pkl")


# In[6]:


df = pd.read_sql("SELECT detector_id from readings group by detector_id;", con)


# In[7]:


df


# In[8]:


result = cur.execute("SELECT detector_id, count(count), MIN(starttime), MAX(starttime) FROM readings WHERE count IS NOT NULL GROUP BY detector_id;")
df = pd.DataFrame(result)
df.to_pickle("proj6_ex02_detector_stat.pkl")


# In[9]:


df


# In[10]:


result = cur.execute("SELECT * FROM  readings WHERE detector_id=146;")
df = pd.DataFrame(result)
df


# 

# In[17]:


result = cur.execute("SELECT detector_id, count,LAG(count) over (ORDER BY starttime) AS LAG FROM  readings WHERE detector_id=146 limit 500;")
df = pd.DataFrame(result)
df.to_pickle("proj6_ex03_detector_146_lag.pkl")
df


# In[22]:


result = cur.execute("SELECT detector_id, count,SUM(count) over (order by starttime rows between 0 preceding and 10 following) FROM  readings WHERE detector_id=146 limit 500;")
df = pd.DataFrame(result)
df.to_pickle("proj6_ex04_detector_146_sum.pkl")
df

