import re
with open('momo.xml', 'r') as file:
    data = file.read()

sent_matches = re.findall(r"payment of ([\d,]+) RWF", data)
received_matches = re.findall(r"received ([\d,]+) RWF", data)

sent_total = sum(int(amt.replace(',', '')) for amt in sent_matches)
received_total = sum(int(amt.replace(',', '')) for amt in received_matches)

print(f"Total sent:     {sent_total:,} RWF")
print(f"Total received: {received_total:,} RWF")

