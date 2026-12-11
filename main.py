from campaign import Campaign
from customer import Customer
from segment import ContractEnding, CapHitter, LightUser, OtherSubscriber


def main():
    segments = [ContractEnding(), CapHitter(), LightUser(), OtherSubscriber()]

    customers = [
        Customer("T042", "Sara Lind", "Malmö", 10.0, 9.0, 2),
        Customer("T043", "Tobias Forge", "Stockholm", 12.0, 8.0, 12),
        Customer("T044", "Marcus Lind", "Uppsala", 30.0, 3.0, 7),
        Customer("T045", "Frida Öberg", "Kiruna", 8.0, 7.0, 9),
    ]

    campaign = Campaign(segments, customers)
    assignments = campaign.assign_all()

    for segment, matched_customers in assignments.items():
        print(f"{segment.name} ({len(matched_customers)} kunder)")
        for customer in matched_customers:
            print(f"  {customer.name}")


if __name__ == "__main__":
    main()