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
    """ Basklassen """
    def __init__(self, name, description):
        self.name = name
        self.description = description

    def __str__(self):
        return f"{self.name}, {self.description}"


class ContractEnding(Segment):
    def __init__(self):
        super().__init__("Avtalet går ut","Högst 2 månader kvar på avtalet")
    def matches(self, customer):
        return customer.months_left_on_contract <= 2

class CapHitter(Segment):
    def __init__(self):
        super().__init__("Slår i taket", "Använder minst 80 % av datamängd")

    def matches(self, customer):
        return customer.data_used_gb * 10 >= customer.data_limit_gb * 8

