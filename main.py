from campaign import Campaign
from customer import Customer
from segment import ContractEnding, CapHitter, LightUser, OtherSubscriber
import csv
    
with open("kundregister.csv", encoding="utf-8") as fil:
    kunder = list(csv.DictReader(fil))

customers = []
for kund in kunder:
    try:
        customers.append(Customer(**kund))
    except ValueError as e:
        print(f"Fel för kund {kund.get('customer_id')}: {e}")

campaign = Campaign(customers)
assignments = campaign.assign_all()

for segment, matched_customers in assignments.items():
    print(f"Valt segment: {segment} Antal kunder: {len(matched_customers)}")
    for customer in matched_customers:
        print(f"{customer}")