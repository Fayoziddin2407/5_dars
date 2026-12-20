gap=input("Gap: ").lower()
unlilar={"a", "e", "i", "o", "u"}

bor=set(gap)&unlilar
yoq=unlilar-set(gap)

print("Har xil unlilar soni:", len(bor))
print("Ishlatilmaganlar:", yoq)