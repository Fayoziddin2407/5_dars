g1=set(input("1-guruh: ").split())
g2=set(input("2-guruh: ").split())

print("Ikkalasida:", g1&g2)
print("Faqat 1-guruhda:", g1-g2)
print("Jami:", len(g1|g2))