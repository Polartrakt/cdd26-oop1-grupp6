import csv

with open("kundregister.csv", encoding="utf-8") as fil:
    kunder = list(csv.DictReader(fil))

for kund in kunder:
    kund["data_limit_gb"] = float(kund["data_limit_gb"])
    kund["data_used_gb"] = float(kund["data_used_gb"])
    kund["months_left_on_contract"] = int(kund["months_left_on_contract"])
# for kund in kunder:
#     print(kund)
# print(kunder)
