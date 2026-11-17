# Building the connection to Talabetak

If the needed APIs do not exist, we could build a small service that lets WASEL
read the required information from your systems. We would like to understand
what access is available and where that service could run.

We suggest starting with rejected driver cancellations, delays and orders with
no recent action. This first connection would read company records and exchange
messages. Changes to company records would stay with your existing process.
Order creation and pickups can be discussed separately later.

| What would help | Examples |
| --- | --- |
| An approved way to read current data | Existing interfaces, restricted database access, an updated copy or a data feed |
| An explanation of the records | Table/field meanings, links between records, status meanings and anonymized examples |
| A way to follow changes | Saved history, change log or automatic updates, including recovery after a disconnection |
| Messaging access | Frinzo documentation, test access and available message/staff events |
| Test and hosting arrangements | Test records, permitted server location, network access and ongoing support |
| Working rules | Responsibilities, timing and evidence that an agreed action happened |

Existing documentation and equivalents are welcome. Unknown items can stay marked
“unknown”. We do not need a full database export to start the discussion.

- [Access and data checklist](access-and-data.md)
- [Setup and joint checks](setup-and-checks.md)
- [Existing API examples](../talabetak-coordination-package/technical-contract.md)
- [Working-rule forms](../talabetak-coordination-package/operations-templates.md)

Please share credentials separately through an agreed secure channel.
