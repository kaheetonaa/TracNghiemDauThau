import time
import random
list=[i+1 for i in range(430)]
sample=random.sample(list,70)
sample=" ".join([str(_q) for _q in sample])
timestamp=str(int(time.time()))
print(sample)
with open("cauhoidachon"+timestamp+".txt","w") as cauhoi:
	cauhoi.write(sample)
