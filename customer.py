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
