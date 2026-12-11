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

    def segment_for(self, customer):
        for segment in self.segments:
            if segment.matches(customer):
                return segment





    # segments = [ContractEnding(), CapHitter(), LightUser(), OtherSubscriber()]

if __name__ == "__main__":
    segments = [ContractEnding(), CapHitter(), LightUser(), OtherSubscriber()]
    
Customers = [ 
    ["T042", "Sara Lind", "Malmö", 10.0, 9.0, 2],
    ["T043", "Tobias Forge", "Stockholm", 12.0, 8.0, 12],
    ["T044", "Marcus Lind", "Uppsala", 30.0, 3.0, 7],
    ["T045", "Frida Öberg", "Kiruna", 8.0, 7.0, 9],
    ]

    campaign = Campaign(segments, customers)
    assignments = campaign.assign_all()

    for segment, matched_customers in assignments.items():
        print(f"Valt segment: {segment}")
        for customer in matched_customers:
            print(f"{customers}")

# spara ner segment och skapa customer lista 
# ladda in kunder från csv filen.
# skriva en specifik kampanj Customer lista


