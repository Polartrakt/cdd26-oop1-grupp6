# Tema 6: Mobiloperatören

Gruppen gör endast detta tema. Gemensamma krav står i `inlämningsuppgift.md`.

Alla abonnemang har ett tak. `data_limit_gb` ska vara större än noll. Obegränsad data ingår inte.

## **Kund**

En kund är en abonnent.

- `customer_id`: `str`
- `name`: `str`
- `city`: `str`
- `data_limit_gb`: `float`
- `data_used_gb`: `float`
- `months_left_on_contract`: `int`

```csv
customer_id,name,city,data_limit_gb,data_used_gb,months_left_on_contract
T001,Nora Lindqvist,Göteborg,10,9.8,14
```

Minst 12 giltiga abonnenter, minst en i varje segment, och minst en ogiltig rad.

## **Segment**

Exakt dessa tre, plus Övriga sist. Alla fyra ärver från basklassen `Segment`. Första träff. Gränserna är inklusive. Jämförelserna skrivs utan division.

| Ordning | Segment | Subklass till `Segment` | Regel | Kampanj |
| --- | --- | --- | --- | --- |
| 1 | Avtalet går ut | `ContractEnding` | `months_left_on_contract <= 2` | Förlängning |
| 2 | Slår i taket | `CapHitter` | `data_used_gb * 10 >= data_limit_gb * 8` | Större abonnemang |
| 3 | Lättanvändare | `LightUser` | `data_used_gb * 10 <= data_limit_gb * 2` | Billigare abonnemang |
| 4 | Övriga | `OtherSubscriber` | Alla som blir kvar | Ingen kampanj |

## **Kampanjlista**

En rad per abonnent. Minst kundnummer, namn, månader kvar och data som ingår. Listan ska gå att skriva för vilket segment som helst.

## **Ogiltig data**

- Tomt namn eller tomt kundnummer.
- Negativ förbrukning eller negativt antal månader.
- Datatak som är noll, negativt eller inte ett tal.
