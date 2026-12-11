class Customer:
    """ En abonnent hos mobiloperatören. """
    def __init__(self, customer_id, name, city, data_limit_gb, data_used_gb, months_left_on_contract):
        self.customer_id = customer_id
        self.name = name
        self.city = city
        self.data_limit_gb = data_limit_gb
        self.data_used_gb = data_used_gb
        self.months_left_on_contract = months_left_on_contract

    @property
    def customer_id(self):
        return self._customer_id

    @customer_id.setter
    def customer_id(self, value):
        self._customer_id = value.strip().capitalize()
        if not self._customer_id:
            raise ValueError("Kund-ID får inte vara tomt.")
        if self._customer_id[0] != "T" or len(self._customer_id) < 4 or not self._customer_id[1:].isdigit():
            raise ValueError("Kund-ID ej giltigt.")

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value.strip().lower().title()
        if not self._name:
            raise ValueError("Namn får inte vara tomt.")

    @property
    def city(self):
        return self._city

    @city.setter
    def city(self, value):
        self._city = value.strip().lower().title()
        if not self._city:
            raise ValueError("Stad får inte vara tomt.")

    @property
    def data_limit_gb(self):
        return self._data_limit_gb

    @data_limit_gb.setter
    def data_limit_gb(self, value):
        try:
            value = float(value)
        except (ValueError, TypeError):
            raise ValueError("Datagräns måste vara ett giltigt tal.")

        if value <= 0:
            raise ValueError("Datagräns får inte vara noll eller negativ.")
        
        self._data_limit_gb = float(value)

    @property
    def data_used_gb(self):
        return self._data_used_gb

    @data_used_gb.setter
    def data_used_gb(self, value):
        try:
            value = float(value)
        except (ValueError, TypeError):
            raise ValueError("Använd data måste vara ett giltigt tal.")

        if value < 0:
            raise ValueError("Använd data får inte vara negativ.")
        
        self._data_used_gb = float(value)

    @property
    def months_left_on_contract(self):
        return self._months_left_on_contract

    @months_left_on_contract.setter
    def months_left_on_contract(self, value):
        try:
            value = int(value)
        except (ValueError, TypeError):
            raise ValueError("Månader kvar på avtal måste vara ett giltigt tal.")
        
        if value < 0:
            raise ValueError("Månader kvar på avtal får inte vara negativa.")
        
        self._months_left_on_contract = int(value)

    def __str__(self):
        return f"Kund: {self.customer_id}, {self.name}, {self.data_used_gb} GB av {self.data_limit_gb} GB, {self.months_left_on_contract} mån kvar."


if __name__ == "__main__":
    # Testa Customer-klassen
    try:
        customer1 = Customer("T001", "Alice Smith", "Stockholm", "10.0", 5.0, 12)
        print(customer1)
    except ValueError as e:
        print(f"Fel vid skapande av kund: {e}")
    
    try:
        customer2 = Customer("T002", "", "Göteborg", 15.0, 7.5, 6)
        print(customer2)
    except ValueError as e:
        print(f"Fel vid skapande av kund: {e}")
