class Customer:
    """ En abonnent hos mobiloperatören. """
    def __init__(self, customer_id, name, city, data_limit_gb, data_used_gb, months_left_on_contract):
        self.customer_id = customer_id
        self.name = name
        self.city = city
        self.data_limit_gb = data_limit_gb
        self.data_used_gb = data_used_gb
        self.months_left_on_contract = months_left_on_contract

    def __str__(self):
        return f"Kund: {self.customer_id}, {self.name}, {self.data_used_gb} GB av {self.data_limit_gb} GB, {self.months_left_on_contract} mån kvar."

class Segment:
    """ Basklassen för kundsegment """
    def __init__(self, name, description):
        self.name = name
        self.description = description

    def __str__(self):
        return f"{self.name}, {self.description}"


class ContractEnding(Segment):
    """Segment för kunder vars avtal går ut inom två månader"""
    def __init__(self):
        super().__init__("Avtalet går ut","Högst 2 månader kvar på avtalet")
    def matches(self, customer):
        return customer.months_left_on_contract <= 2

class CapHitter(Segment):
    """Segment för kunder som använt minst 80% av datamängd"""
    def __init__(self):
        super().__init__("Slår i taket", "Använder minst 80 % av datamängd")

    def matches(self, customer):
        return customer.data_used_gb * 10 >= customer.data_limit_gb * 8

class LightUser(Segment):
    """Segment för kunder som använt högst 20% av sin datamängd"""
    def __init__(self):
        super().__init__("Lättanvändare", "Använder högst 20 % av datamängd") 
    def matches(self, customer):
        return customer.data_used_gb * 10 <= customer.data_limit_gb * 2

class OtherSubscriber(Segment):
    """Segment med alla kunder som inte matchar något annat"""
    def __init__(self):
        super().__init__("Övriga kunder", "Alla som innte passar in i något annat segment")
    def matches(self, customer):
        return True


if __name__ == "__main__":
    sara = Customer("T042", "Sara Lind", "Malmö", 10.0, 9.0, 2)
    print(sara)

    segments = [ContractEnding(), CapHitter(), LightUser(), OtherSubscriber()]

    for segment in segments:
        if segment.matches(sara):
            print(f"Valt segment: {segment}")
            break


    