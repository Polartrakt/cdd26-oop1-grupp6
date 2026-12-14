from campaign import Campaign
from customer import Customer
from segment import ContractEnding, CapHitter, LightUser, OtherSubscriber
import csv
try:
    with open("kundregister.csv", encoding="utf-8", newline="") as fil:
        kunder = list(csv.DictReader(fil))
except FileNotFoundError:
    print("Filen kundregister.csv hittades inte.")
    kunder = []

customers = []
for kund in kunder:
    try:
        customers.append(Customer(**kund))
    except ValueError as e:
        print(f"Fel för kund {kund.get('customer_id')}: {e}")

campaign = Campaign(customers)
assignments = campaign.assign_all()

for segment, matched_customers in assignments.items():
    print(f"\nSegment: {segment} \nAntal kunder: {len(matched_customers)}")
  
    # for customer in matched_customers:
    #     print(f"{customer}")
for segment, matched_customers in assignments.items():
    if segment.name == "Avtalet går ut":
        print(f"\nSegment: Avtalet går ut")
        for customer in matched_customers:
            print(f"{customer}")
    