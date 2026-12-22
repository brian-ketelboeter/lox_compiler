import os
import pandas as pd
import requests
source_file = "/home/brian/myData.csv"
new_file = "/home/brian/practice/osPlay/myData.csv"

"""try:
#    d = pd.read_csv(source_file)
    print(d.head())
%    os.replace(source_file,new_file)
%except FileNotFoundError:
%    print("Oh that file isn't there anymore!")
"""
try:
    df = pd.read_csv(new_file)
    print(df.head) 
except:
    print("Sorry, no file")

print(f"Columns: {df.columns} ")

unique = df['GEO'].unique()
sk = unique[1]
print(sk)

df_sask = df[df['GEO']==sk]
print(df_sask.head())

"""
Next step is to use python to open a file online and read the data.
"""
pge = "https://dashboard.saskatchewan.ca/business-economy/key-economic-indicators/capital-investment"

"""
pge is the page but I am not sure how to grab the csv 
file from that page.
"""