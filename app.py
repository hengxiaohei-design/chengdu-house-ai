{\rtf1\ansi\ansicpg1252\cocoartf2820
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 import streamlit as st\
import pandas as pd\
from xgboost import XGBRegressor\
import numpy as np\
\
st.title("\uc0\u25104 \u37117 \u25151 \u20215 \u20998 \u26512 Demo")\
\
# \uc0\u35835 \u21462 \u25968 \u25454 \
df = pd.read_csv("chengdu_housing_v3.csv")\
\
# \uc0\u27169 \u22411 \
X = df[["size", "age", "metro_distance", "school_level"]]\
y = df["price"]\
\
model = XGBRegressor()\
model.fit(X, y)\
\
# \uc0\u36755 \u20837 \
size = st.slider("\uc0\u38754 \u31215 ", 50, 150, 90)\
age = st.slider("\uc0\u25151 \u40836 ", 0, 30, 5)\
metro = st.slider("\uc0\u22320 \u38081 \u36317 \u31163 ", 0, 2000, 500)\
school = st.selectbox("\uc0\u23398 \u21306 ", ["\u26222 \u36890 ", "\u20013 \u31561 ", "\u20248 \u36136 "])\
\
school_map = \{"\uc0\u26222 \u36890 ":1, "\u20013 \u31561 ":2, "\u20248 \u36136 ":3\}\
\
if st.button("\uc0\u39044 \u27979 "):\
    pred = model.predict(np.array([[size, age, metro, school_map[school]]]))[0]\
    st.write(f"\uc0\u39044 \u27979 \u20215 \u26684 \u65306 \{int(pred)\} \u20803 /\u13217 ")}