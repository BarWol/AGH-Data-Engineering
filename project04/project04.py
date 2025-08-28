#!/usr/bin/env python
# coding: utf-8

# In[103]:


import json
with open("proj4_params.json",encoding='utf-8') as file:
    params = json.load(file)


# In[104]:


import geopandas
gdf = geopandas.read_file("proj4_points.geojson")
print(gdf)
gdf.plot()
# for id in gdf['lamp_id']:
gdf.to_crs('epsg:2180', inplace=True)
gdf.crs    


# In[105]:


#df = geopandas.sjoin(gdf,gdf,how='left',predicate='dwithin',distance=100)
#df.lamp_id_left.value_counts()
#count = df.groupby('lamp_id_left')['lamp_id_left'].count()
#count.head()


# In[106]:


gdf_buffer = gdf.copy()
gdf_buffer['geometry'] = gdf_buffer.buffer(100)
join = geopandas.sjoin(gdf,gdf_buffer,how='left', predicate = 'within')

count = join.groupby('lamp_id_left').size()

count.index.name = 'lamp_id'        
count.name = 'count'      


# In[107]:


count.head()


# In[108]:


count.to_csv("proj4_ex01_counts.csv")


# In[109]:


gdf.head()
import re

gdf_ = gdf.copy()
gdf_ = gdf_.to_crs("epsg:4326")
gdf2 = gdf_.loc[:,['lamp_id']]
gdf2['lat'] = gdf_['geometry'].apply(lambda x: round(x.y,7))
gdf2['lon'] = gdf_['geometry'].apply(lambda x: round(x.x,7))

gdf2.head()
gdf2.to_csv("proj4_ex01_coords.csv",index=False)


# In[110]:


gdf2.head()


# In[ ]:


import pyrosm
fp = pyrosm.get_data('cracow')
osm = pyrosm.OSM(fp)
gdf_driving = osm.get_network(network_type="driving")


# In[ ]:


gdf_driving.to_crs('epsg:2180', inplace=True)
gdf_driving.plot


# In[ ]:


gdf_driving2 = gdf_driving.copy()
gdf_driving2 =gdf_driving2[gdf_driving2['highway'] == 'tertiary']
gdf_driving2.tail()


# In[ ]:


gdf_driving3 = geopandas.GeoDataFrame()
gdf_driving3["osm_id"] = gdf_driving2["id"]
gdf_driving3["name"] = gdf_driving2["name"]
gdf_driving3["geometry"] = gdf_driving2["geometry"]

gdf_driving3.to_file("proj4_ex02_roads.geojson", driver="GeoJSON")


# In[ ]:


gdf_driving3.head()


# In[ ]:


gdf_driving3.plot(figsize=(15, 10))


# In[ ]:





# In[ ]:


from shapely.geometry import CAP_STYLE
gdf_driving4 = gdf_driving3.copy()
gdf_driving4["geometry"] = gdf_driving4['geometry'].buffer(50,cap_style=1)
gdf_driving4.head()
gdf5 = geopandas.sjoin(gdf,gdf_driving4,predicate='within',how='inner')


# In[ ]:


gdf5.tail()
counts = gdf5.groupby('name').size().reset_index(name="point_count")
counts.head()
counts.to_csv("proj4_ex03_streets_points.csv",index=False,header=False)


# In[ ]:


counts.head()


# In[ ]:






# In[ ]:





# In[ ]:


countries = geopandas.read_file('proj4_countries.geojson')
countries.head()
countries = countries.to_crs(epsg=3857)
countries.to_pickle("proj4_ex04_gdf.pkl")
import contextily as cx
import matplotlib.pyplot as plt
for country in countries['name']:
    cn = countries[countries['name'] == country]
    ax = countries[countries['name'] == country].boundary.plot(figsize=(15, 10))
    cx.add_basemap(ax,crs=cn.crs.to_string())
    name = country.lower()
    plt.savefig(f'proj4_ex04_{name}.png')
    plt.close()
        


# In[ ]:




