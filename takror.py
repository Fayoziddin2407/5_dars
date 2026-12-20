n=int(input("n: "))
s=[]
for i in range(n):
    s.append(int(input("Son: ")))

if len(s)!=len(set(s)):
    print("Takrorlanuvchi son bor")
    korilgan=set()
    takror=set()
    for x in s:
        if x in korilgan:
            takror.add(x)
        korilgan.add(x)
    print("Takrorlanganlar:", takror)
else:
    print("Takrorlanuvchi son yo'q")