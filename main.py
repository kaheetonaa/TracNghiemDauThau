import pandas as pd
from bs4 import BeautifulSoup
with open('index.htm') as _page: 
	web = BeautifulSoup(_page)
text=web.get_text(separator='#').split("#")
data=[]
for i in range(430):
	START_INDEX=24+21*i #bat dau tu dong 24, moi cau hoi gom 22
	Q=text[START_INDEX+2] #question
	A=text[START_INDEX+6] #A
	B=text[START_INDEX+10] #B
	C=text[START_INDEX+14] #C
	D=text[START_INDEX+18] #D
	RESULT=text[START_INDEX+20] #D
	data+=[{"Q":Q,"A":A,"B":B,"C":C,"D":D,"KQ":RESULT}]
data=pd.DataFrame(data)
print(data)
data.to_csv("data.csv")
