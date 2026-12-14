from unittest import result

from customer import Customer
from segment import ContractEnding, CapHitter, LightUser, OtherSubscriber

class Campaign:
    def __init__(self, customers):
        self.customers = customers
        self.segments = [
            ContractEnding(),
            CapHitter(),
            LightUser(),
            OtherSubscriber(),
        ]


    def assign_all(self):
        assignments = {segment: [] for segment in self.segments}

        for customer in self.customers:
            for segment in self.segments:
                if segment.matches(customer):
                    assignments[segment].append(customer)
                    break  #Stoppar kunden från att testas mot fler segment

        return assignments

    #def assign_all(self):
       #for segment in self.segments:
           # matched_customers = []
           # for customer_data in self.customers:
               # customer = Customer(*customer_data)
                #if segment.matches(customer):
                    #matched_customers.append(customer)
           # assignments[segment] = matched_customers
        #return assignments




    # segments = [ContractEnding(), CapHitter(), LightUser(), OtherSubscriber()]

if __name__ == "__main__":
    segments = [ContractEnding(), CapHitter(), LightUser(), OtherSubscriber()]
    kunder = [ 
    {"customer_id": "T042", "name": "Sara Lind", "city": "Malmö", "data_limit_gb": 10.0, "data_used_gb": 9.0, "months_left_on_contract": 2},
    {"customer_id": "T043", "name": "Tobias Forge", "city": "Stockholm", "data_limit_gb": 12.0, "data_used_gb": 8.0, "months_left_on_contract": 12},
    {"customer_id": "T044", "name": "Marcus Lind", "city": "Uppsala", "data_limit_gb": 30.0, "data_used_gb": 3.0, "months_left_on_contract": 7},
    {"customer_id": "T045", "name": "Frida Öberg", "city": "Kiruna", "data_limit_gb": 8.0, "data_used_gb": 7.0, "months_left_on_contract": 9}
    ]

    customers = []
    for kund in kunder:
        customers.append(Customer(**kund))

    campaign = Campaign(customers)
    assignments = campaign.assign_all()

    for segment, matched_customers in assignments.items():
        print(f"Valt segment: {segment}")
        for customer in matched_customers:
            print(f"{customer}")

# spara ner segment och skapa customer lista 
# ladda in kunder från csv filen.
# skriva en specifik kampanj Customer lista


