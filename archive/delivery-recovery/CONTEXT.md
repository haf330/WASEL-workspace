# Delivery operations

Language for the delivery recovery domain.

## Language

**Order**:
A customer's delivery request containing one or more parcels that must travel and be delivered together.
_Avoid_: Parcel

**Parcel**:
An individually identified physical item within an order. Each parcel is checked at handoff, even when the order moves as one unit.
_Avoid_: Order

**Transfer batch**:
A set of complete orders proposed for transfer from one driver to one receiving driver in a single handoff. The batch changes custody as a whole after full confirmation.
_Avoid_: Partial handoff

**Recovery incident**:
A tracked interruption to an assigned route that affects one or more undelivered parcels. It is distinct from each parcel's continuing delivery lifecycle.
_Avoid_: Case

**Driver offer**:
A proposed transfer of specified parcel work sent to a candidate driver for a response. It does not change the parcel's assignment or custody.

**Provisional acceptance**:
A candidate driver's conditional agreement to a driver offer before dispatcher approval. A driver may hold only one at a time; it does not change parcel assignment or custody.
_Avoid_: Assignment

**Reschedule**:
A recorded decision to defer an order's delivery to a future attempt. The order and its parcels remain active in the delivery system.
_Avoid_: Completion

**Pending return**:
An approved decision to send an order back before its physical return is confirmed.
_Avoid_: Returned
