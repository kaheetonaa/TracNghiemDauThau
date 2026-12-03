import argparse
import pandas as pd

parser = argparse.ArgumentParser(
                    prog='Bo gen cau hoi',
                    description='Gen ra cau hoi',
                    epilog='Dien vao cau hoi tu 1-430')
parser.add_argument("--q",help="list danh sach cau hoi. vd '1 2 3 4 5'")
parser.print_help()
args = parser.parse_args()
"""
<quiz>
Question text goes here 
- [x] Correct answer 
- [ ] Incorrect answer
- [ ] Another incorrect answer

Optional content revealed after correct answer
</quiz>
"""

data=pd.DataFrame(pd.read_csv("data.csv"))
cauhoi=args.q.split(" ")

text=""

for i in cauhoi:
	i=int(i)-1
	text+="<quiz>\n"
	text+=data["Q"][i]+"\n"
	for j in ["A","B","C","D"]:
		if data["KQ"][i]==j:
			_check="[x]"
		else:
			_check="[ ]"
		text+="- "+_check+" "+data[j][i]+"\n"
	text+="</quiz>\n"

print(text)

with open("cauhoidauthau/docs/index.md","w") as index:
	index.write(text)

