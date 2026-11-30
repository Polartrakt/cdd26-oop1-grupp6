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
ContractEnding = []
CapHitter = []
LightUser = []
OtherSubscriber = []
räknare_CE = 0
räknare_CH = 0
räknare_LU = 0
räknare_OS = 0
for kund in kunder:
    if kund["months_left_on_contract"] <= 2:
        ContractEnding.append(kund)
        räknare_CE += 1
    elif kund["data_used_gb"] * 10 >= kund["data_limit_gb"] * 8:
        CapHitter.append(kund)
        räknare_CH += 1
    elif kund["data_used_gb"] * 10 <= kund["data_limit_gb"] * 2:
        LightUser.append(kund)
        räknare_LU += 1
    else:
        OtherSubscriber.append(kund)
        räknare_OS += 1
# print(ContractEnding)
# print(CapHitter)
# print(LightUser)
# print(OtherSubscriber)
print(räknare_CE)
print(räknare_CH)
print(räknare_LU)
print(räknare_OS)
