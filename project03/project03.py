#!/usr/bin/env python
# coding: utf-8

# In[335]:


import json
import pickle

import pandas as pd

with open("proj3_data1.json", "r") as f:
    df1 = pd.json_normalize(json.loads(f.read()))
with open("proj3_data2.json", "r") as f:
    df2 = pd.json_normalize(json.loads(f.read()))
with open("proj3_data3.json", "r") as f:
    df3 = pd.json_normalize(json.loads(f.read()))
df = pd.concat([df1, df2, df3], ignore_index=True)
print(df)
df.to_json("proj3_ex01_all_data.json", orient='index')


# In[336]:


import numpy as np
file_path = "proj3_ex02_no_nulls.csv"
nan_df = pd.DataFrame()
nan_labels = []
for label,content in df.items():
  counter = 0
  for i in content:

    if pd.isnull(i):
      counter += 1
  if counter != 0:
    nan_labels.append([label,counter])
nan_df = pd.DataFrame(nan_labels)

nan_df.to_csv(file_path, header=False, index=False)


# In[337]:


import json
with open("proj3_params.json","r") as file:
  params = json.load((file))
print(params)


# In[338]:


df["description"] = df.apply(lambda row: ' '.join([row[col] for col in params['concat_columns']]),axis=1)
df.to_json("proj3_ex03_descriptions.json",orient='columns')







# In[339]:


df2 = pd.read_json("proj3_more_data.json")
print(df2)
print(params["join_column"])
df.head()


# In[340]:


df3 = df.merge(df2, on=params['join_column'], how = 'left')
df3.to_json("proj3_ex04_joined.json")
df3


# In[341]:


import re
for i, r in df3.iterrows():
  description = re.sub(r'[ ]', '_', r['description']).lower()
  file_name = f"proj3_ex05_{description}.json"
  row = r.drop('description').to_dict()

  for key, value in row.items():
    if pd.isna(value):
      row[key] = None
  with open(file_name, "w") as f:
        json.dump(row, f, indent=4)


# In[342]:


#int 5 exercise
int_cols = (params['int_columns'])

import re
for i, r in df3.iterrows():
  description = re.sub(r'[ ]', '_', r['description']).lower()
  file_name = f"proj3_ex05_int_{description}.json"
  row = r.drop('description').to_dict()

  for key, value in row.items():
    if pd.isna(value):
      row[key] = None
  for col in int_cols:
    if row[col]!=None:
      row[col] = int (row[col])
  with open(file_name, "w") as f:
        json.dump(row, f, indent=4)


# In[343]:


#6 exercise
#print(params["aggregations"])
l = {}
for ag in params["aggregations"]:
  name = ag[1]+"_"+ag[0]
  l[name] = df3[ag[0]].agg(ag[1])
with open("proj3_ex06_aggregations.json","w") as file:
  json.dump(l,file)
print(l)


# In[344]:


#7 exercise
gb = params["grouping_column"]
numeric_cols= df3.select_dtypes(include = 'number').columns.tolist()

cols = list(set(numeric_cols+[gb]))
#odpowiednik having czyli filter
df7_group_obj = df3[cols].groupby(gb).filter(lambda  x: len(x)>1)
df7 = df7_group_obj.groupby(gb).mean()
print(df7)
df7.to_csv("proj3_ex07_groups.csv", header=True, index=True)


# In[345]:


pivot_index = params['pivot_index']
print(pivot_index)
pivot_columns = params['pivot_columns']
print(pivot_columns)
pivot_values = params['pivot_values']
print(pivot_values)
print("\n")
# row_df = df3[pivot_index]
# print(f"row df \n {row_df}")
# cols = df3['fuel_type'].unique()
# df8 = df3.groupby(row_df.tolist()+df3[pivot_columns].tolist())[pivot_values].max()
# print(df8)
# for make in row_df:
#   m_dict = {}
#   for col in cols:
#     m_dict[col] = df3[pivot_values]
# #    print(df3[pivot_values])
# col_df = pd.DataFrame(columns = cols)

df8 = pd.pivot_table(df3,
                     index=pivot_index,
                     columns=pivot_columns,
                     values=pivot_values,
                     aggfunc='max')
df8.columns.name = None # to usuwa fuel type z pivot table
df8.head()
df8.to_pickle("proj3_ex08_pivot.pkl")


# In[346]:


# proj3_ex08_melt.csv.
param = params['id_vars']
print(param)
df8_2 = df3.melt(id_vars=param)
df8_2.to_csv("proj3_ex08_melt.csv", header=True,index=False)
print(df8_2)


# In[347]:


df = pd.read_csv("proj3_statistics.csv")
df_melted = df.melt(id_vars=df.columns[0], var_name="make", value_name="value")
print(df_melted)
df_melted[['brand', 'year']] = df_melted['make'].str.split('_', expand=True)
print(df_melted.head())

print(df_melted.head())
df_pivoted = df_melted.pivot(
  index = ["Country","year"],
  columns = "brand",
  values= "value"
)

df_pivoted.to_pickle("proj3_ex08_stats.pkl")


# In[348]:


df_pivoted


