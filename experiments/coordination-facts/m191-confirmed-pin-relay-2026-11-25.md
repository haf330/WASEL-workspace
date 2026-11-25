# M191 confirmed pin relay offline evidence

App `7a50fcb`, points coordination. Six signed WhatsApp webhook cases used invented
messages and structured model replies, local SQLite and a mocked Meta transport.
These are the outbound JSON payloads captured by the transport.

Each case retained the driver's attempted pin for 8 Mill Lane as separate evidence.
The driver was first asked to call the customer. In the merchant case, WASEL asked
the merchant after the driver reported calling without getting an answer.
The changed-address case refused the driver delivery request and left the Branch
Manager's proposal pending. The driver and manager writers were also tested with
the attempted URL in their draft wording. Each clarification case refused the
unusable pin action and sent the existing clarification question.

The fixtures verify case attribution and rendering when the agent cites the right
reply. Live selection of the citation, real-phone delivery and Frinzo are unverified.

Attempted URL stored in the cases

```text
https://www.google.com/maps/search/?api=1&query=33.89123456789123%2C35.50123456789123
```

## Driver receives the confirmed native pin

```json
{
  "messaging_product": "whatsapp",
  "recipient_type": "individual",
  "to": "96170000002",
  "type": "text",
  "text": {
    "body": "SIMULATED - no real delivery\nPlease try delivery there this trip if you can. Tell me what happens.\n\n12 Cedar Street, Beirut\nblue door\nhttps://www.google.com/maps/search/?api=1&query=33.897654321%2C35.507654321",
    "preview_url": false
  }
}
```

## Driver receives the link relayed by the merchant

```json
{
  "messaging_product": "whatsapp",
  "recipient_type": "individual",
  "to": "96170000002",
  "type": "text",
  "text": {
    "body": "SIMULATED - no real delivery\nPlease try delivery there this trip if you can. Tell me what happens.\n\n12 Cedar Street, Beirut\nblue door\nhttps://www.google.com/maps/search/?api=1&query=33.897654321%2C35.507654321&utm_source=Invented%20Source#Fixture",
    "preview_url": false
  }
}
```

## Branch Manager receives the changed address for approval

```json
{
  "messaging_product": "whatsapp",
  "recipient_type": "individual",
  "to": "96170000003",
  "type": "text",
  "text": {
    "body": "SIMULATED - no real delivery\nOrder SIM-dcff8860c1354628bcda39068e51193b-000001 · Invented Customer\nDelivery delay · تأخير التوصيل\n\nWhat happened: The driver followed an old pin. The customer has moved.\nSuggestion: Approve or decline delivery at 27 Pine Avenue, Beirut. The customer confirmed this address and pin through the driver.\nhttps://www.google.com/maps/search/?api=1&query=33.897654321%2C35.507654321&utm_source=Invented%20Source#Fixture\nIf they stay silent: Keep the parcel at the branch.\n\nWhat should happen with this order?\nReply \"details\" for the full report and everyone's exact words.",
    "preview_url": false
  }
}
```

## Driver clarifies two links in one confirmation

```json
{
  "messaging_product": "whatsapp",
  "recipient_type": "individual",
  "to": "96170000002",
  "type": "text",
  "text": {
    "body": "SIMULATED - no real delivery\nWhich exact pin did the customer confirm for this order?",
    "preview_url": false
  }
}
```

## Driver clarifies a link cited from another order

```json
{
  "messaging_product": "whatsapp",
  "recipient_type": "individual",
  "to": "96170000002",
  "type": "text",
  "text": {
    "body": "SIMULATED - no real delivery\nOrder SIM-abe07a70fd984dc09b21fa26c85f9f97-000001 · Invented Customer\nDelivery delay\n\nWhich exact pin did the customer confirm for this order?",
    "preview_url": false
  }
}
```

## Driver clarifies an attempted pin cited as the destination

```json
{
  "messaging_product": "whatsapp",
  "recipient_type": "individual",
  "to": "96170000002",
  "type": "text",
  "text": {
    "body": "SIMULATED - no real delivery\nWhich exact pin did the customer confirm for this order?",
    "preview_url": false
  }
}
```
