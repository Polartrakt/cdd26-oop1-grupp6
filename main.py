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

with open("Förlängning.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["customer_id", "name", "city", "data_limit_gb", "data_used_gb", "months_left_on_contract"])
    writer.writerows([[customer.customer_id, customer.name, customer.city, customer.data_limit_gb, customer.data_used_gb, customer.months_left_on_contract] 
        for segment, matched_customers in assignments.items() 
        if segment.name == "Avtalet går ut" 
        for customer in matched_customers])

with open("Större_abonnemang.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["customer_id", "name", "city", "data_limit_gb", "data_used_gb", "months_left_on_contract"])
    writer.writerows([[customer.customer_id, customer.name, customer.city, customer.data_limit_gb, customer.data_used_gb, customer.months_left_on_contract] 
        for segment, matched_customers in assignments.items() 
        if segment.name == "Slår i taket" 
        for customer in matched_customers])

with open("Billigare_abonnemang.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["customer_id", "name", "city", "data_limit_gb", "data_used_gb", "months_left_on_contract"])
    writer.writerows([[customer.customer_id, customer.name, customer.city, customer.data_limit_gb, customer.data_used_gb, customer.months_left_on_contract] 
        for segment, matched_customers in assignments.items() 
        if segment.name == "Lättanvändare" 
        for customer in matched_customers])
