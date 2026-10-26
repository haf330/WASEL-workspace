window.WASEL_WORKFLOW = {
  "scopes": {
    "intake": {
      "title": "Capture order details",
      "short": "Order intake",
      "status": "discussed",
      "location": "Merchant order entry / warehouse data entry",
      "description": "Convert merchant messages into a customer-specific order without making the merchant fill every field separately.",
      "trigger": "A merchant supplies order information through the approved WhatsApp channel, or warehouse staff need to enter an unregistered order.",
      "question": "Which fields are supported, and what still needs clarification?",
      "read": [
        "Existing order references and possible duplicates",
        "Required fields and merchant profile",
        "Original message and any available order documents"
      ],
      "contacts": [
        "Merchant through official CS coordination",
        "Receiving staff when they supply missing order information"
      ],
      "writes": [
        "Create or complete an order through a supported interface, under agreed submission rules"
      ],
      "notAllowed": [
        "Invent an address, amount or currency",
        "Create another order merely because a message was repeated",
        "Assume order creation also requests pickup"
      ],
      "inspect": "Compare the message with required fields and existing records.",
      "ask": "Ask only for missing or ambiguous details.",
      "action": "Submit the supported fields and retain the official order reference.",
      "wait": "Resume after clarification or an uncertain submission result has been checked.",
      "escalate": "Conflicting identity or required information remains unresolved.",
      "example": "A merchant sends a customer name, phone, location and amount in one message. If the currency is unclear, WASEL asks for it. It checks for an existing order before a permitted submission. This is an illustrative exchange.",
      "confirm": "Actual mandatory fields, order-creation permission, duplicate protection and CS channel access."
    },
    "pickup": {
      "title": "Investigate unconfirmed pickup",
      "short": "Pickup investigation",
      "status": "discussed",
      "location": "Merchant handoff to the assigned pickup driver",
      "description": "Investigate when an agreed pickup should have happened but driver custody is not confirmed.",
      "trigger": "A recorded commitment expects this order in a specific driver’s custody by a specific time, but its required confirmation is absent.",
      "question": "Did collection fail, did the arrangement change, or is its confirmation missing?",
      "read": [
        "Current pickup assignment and commitment",
        "Order and pickup history",
        "Existing staff actions and handoff confirmations"
      ],
      "contacts": [
        "Assigned driver",
        "Merchant through the approved CS workflow",
        "Responsible CS or operations staff"
      ],
      "writes": [
        "Record sourced findings and follow-up",
        "Apply a specifically delegated arrangement change only if supported"
      ],
      "notAllowed": [
        "Treat a missing scan as proof of failed collection",
        "Invent an expected time",
        "Reassign work without authority and feasibility checks"
      ],
      "inspect": "Check the current assignment and whether staff already resolved the gap.",
      "ask": "Ask the party who can distinguish the remaining explanations.",
      "action": "Coordinate the supported next action; apply only a delegated change.",
      "wait": "Follow the agreed next checkpoint or physical confirmation.",
      "escalate": "No supported permitted response remains, or custody is still uncertain.",
      "example": "The merchant says goods were handed over, but the app still shows no pickup. WASEL checks the driver’s confirmation before treating the case as an actual missed collection. This is an illustrative case.",
      "confirm": "Where expected pickup times and driver custody are recorded, available events and action-specific authority."
    },
    "handoff": {
      "title": "Reconcile handoff evidence",
      "short": "Handoff evidence",
      "status": "discussed",
      "location": "Collection driver to the first receiving warehouse",
      "description": "Resolve discrepancies between pickup reports, goods received and the supporting records.",
      "trigger": "Receipt, quantity, identity or reported condition conflicts with the sending party’s account, or expected receipt is unconfirmed.",
      "question": "What does each attributable source establish about this handoff?",
      "read": [
        "Pickup and receiving records",
        "Order/package identifiers and recorded quantities",
        "Available messages, scans, photos or signed handoff records"
      ],
      "contacts": [
        "Collection driver",
        "Receiving warehouse staff",
        "Merchant or CS when their information is relevant"
      ],
      "writes": [
        "Record sourced discrepancies and assessments",
        "Request a supported record correction under company rules"
      ],
      "notAllowed": [
        "Guarantee that available evidence resolves every dispute",
        "Claim a physical inspection the agent did not perform",
        "Count an order as received solely from a driver’s assertion"
      ],
      "inspect": "Compare identifiers, quantities, source times and the actual claims.",
      "ask": "Seek the missing record or a focused physical confirmation.",
      "action": "Record the supported finding or apply a permitted, evidenced correction.",
      "wait": "Retain the unresolved goods and follow up for the missing confirmation.",
      "escalate": "Evidence is missing or irreconcilable; preserve uncertainty for a named owner.",
      "example": "The pickup record says ten packages, while the warehouse records nine. WASEL compares the actual references and asks both parties what supports the difference. It does not infer a loss from the counts alone. Illustrative case.",
      "confirm": "How orders and packages are identified, handoff evidence requirements and who may correct receipt records."
    },
    "data": {
      "title": "Resolve order discrepancies",
      "short": "Order discrepancies",
      "status": "discussed",
      "location": "Warehouse system check and order-data completion",
      "description": "Clarify unclear order matches, missing fields and conflicting data before processing continues.",
      "trigger": "Received goods cannot be matched confidently, required information is missing, or sources conflict.",
      "question": "Is this a missing order, a duplicate, incomplete data or a conflicting source?",
      "read": [
        "Current orders and original identifiers",
        "Merchant-supplied details and warehouse intake",
        "Required-field checks and the latest recorded corrections"
      ],
      "contacts": [
        "Merchant through CS",
        "Warehouse data-entry staff",
        "Owner of the disputed information"
      ],
      "writes": [
        "Complete or correct specifically permitted fields using an attributable source"
      ],
      "notAllowed": [
        "Treat an API outage as proof that an order does not exist",
        "Merge different orders on a weak similarity",
        "Guess COD values or overwrite a newer staff correction"
      ],
      "inspect": "Search for a current match and compare the relevant original sources.",
      "ask": "Clarify the exact missing or contradictory detail.",
      "action": "Use the correct record or complete a supported correction.",
      "wait": "Keep the order owned until its required information is resolved.",
      "escalate": "Identity, financial details or conflicting sources cannot be resolved within authority.",
      "example": "A package label and system record show different phone numbers. WASEL seeks the authoritative clarification instead of choosing whichever source it read last. Illustrative case.",
      "confirm": "Required fields, order matching, correction rights and protection against concurrent staff edits."
    },
    "routing": {
      "title": "Resolve routing conflict",
      "short": "Routing clarification",
      "status": "discussed",
      "location": "Sorting by destination zone and serving branch",
      "description": "Resolve the uncertainty around a route assignment while using Talabetak’s actual coverage rules.",
      "trigger": "The address is ambiguous, the selected branch conflicts with the address, or a correction changes the destination area.",
      "question": "Which confirmed destination and coverage rule should determine the branch?",
      "read": [
        "Current address, zone and branch",
        "Company-approved coverage mapping",
        "Sorting/transfer state and relevant address corrections"
      ],
      "contacts": [
        "Merchant or authorized address source through CS",
        "Operations or the relevant Branch Manager"
      ],
      "writes": [
        "Apply an explicitly permitted destination correction after checking affected work"
      ],
      "notAllowed": [
        "Invent a branch coverage boundary",
        "Assume a changed field physically moves the goods",
        "Treat normal coverage lookup as a reason to invoke an agent"
      ],
      "inspect": "Compare the supported address and existing branch against the coverage mapping.",
      "ask": "Obtain the missing locality or resolve conflicting instructions.",
      "action": "Coordinate and apply the supported routing correction within delegated rules.",
      "wait": "Follow affected sorting or transfer work until the next confirmation.",
      "escalate": "Coverage, location or the authority to redirect remains unresolved.",
      "example": "A Baalbek pickup contains an order with an unclear destination. WASEL clarifies the locality before deciding whether the goods stay for local delivery or need the Beirut path. Illustrative case.",
      "confirm": "Coverage mapping, address authority, current physical location and supported branch/zone changes."
    },
    "transfer": {
      "title": "Investigate transfer gap",
      "short": "Transfer investigation",
      "status": "discussed",
      "location": "Planned warehouse movement and receiving confirmation",
      "description": "Follow a missed departure, unconfirmed arrival or mismatch affecting an inter-warehouse transfer.",
      "trigger": "A planned transfer milestone is missed, or sending and receiving records disagree about affected orders.",
      "question": "Which orders moved, which remain, and what commitment now needs a response?",
      "read": [
        "Actual transfer schedule and available manifest",
        "Sending, loading and receiving records",
        "Affected orders, current holders and downstream commitments"
      ],
      "contacts": [
        "Sending and receiving warehouse staff",
        "Transfer driver or responsible operations staff"
      ],
      "writes": [
        "Record the supported next action for each affected order",
        "Apply a specifically authorized plan revision if feasible and supported"
      ],
      "notAllowed": [
        "Treat every warehouse wait as a delay",
        "Assume every transfer has a manifest or that its API exposes one",
        "Close the whole transfer when only some orders are accounted for"
      ],
      "inspect": "Compare the planned movement with available departure and receipt evidence.",
      "ask": "Find whether goods stayed, departed late, arrived unrecorded or remain uncertain.",
      "action": "Coordinate a feasible next movement and preserve remaining order obligations.",
      "wait": "Resume at the agreed departure/receipt checkpoint or an incoming confirmation.",
      "escalate": "Goods remain unaccounted for or no supported within-policy arrangement is available.",
      "example": "Only part of a planned transfer is confirmed received. WASEL reconciles individual orders and retains the outstanding work. A daily/every-other-day schedule is assessed against the actual plan. Illustrative case.",
      "confirm": "Whether transfers have job IDs/manifests, their schedules, departure/receipt events and change permissions."
    },
    "dispatch": {
      "title": "Investigate dispatch blocker",
      "short": "Dispatch support",
      "status": "pending",
      "location": "Branch preparation and driver dispatch",
      "description": "Candidate scope: investigate a readiness, assignment or loading blocker before a recorded dispatch commitment is missed.",
      "trigger": "A company-defined dispatch checkpoint is missed, or branch staff report an unresolved blocker.",
      "question": "What is blocking departure, and which supported arrangement is feasible?",
      "read": [
        "Branch plan and current assignments",
        "Order readiness and actual loading confirmations",
        "Affected commitments and recorded driver availability"
      ],
      "contacts": [
        "Branch Manager",
        "Relevant warehouse staff and assigned driver"
      ],
      "writes": [
        "Only explicitly delegated dispatch changes supported by the system"
      ],
      "notAllowed": [
        "Load absent goods through a status edit",
        "Assume route-reassignment authority",
        "Promise an atomic multi-order change without vendor support"
      ],
      "inspect": "Check readiness, assignment and the current branch plan.",
      "ask": "Resolve the decision-changing constraint with its responsible person.",
      "action": "Coordinate a feasible plan or request the required human decision.",
      "wait": "Check actual loading and departure after any arrangement.",
      "escalate": "A change exceeds delegated authority or required feasibility information is unavailable.",
      "example": "Some assigned orders are not ready for a planned departure. WASEL could investigate the cause and affected commitments before proposing an arrangement. Candidate example, not a company incident.",
      "confirm": "Review this scope with Talabetak: meaningful checkpoints, preparation constraints, assignments and authority."
    },
    "delay": {
      "title": "Coordinate delayed order",
      "short": "Delay coordination",
      "status": "pending",
      "location": "Driver Delay status and CS follow-up",
      "description": "Candidate scope: investigate a delay and carry the permitted next action through replies and later events.",
      "trigger": "A Delay event, an agreed missed follow-up, or a company-defined lateness/inactivity rule identifies work needing attention.",
      "question": "What information or agreement would make the next attempt executable?",
      "read": [
        "Delay reason, attempt history and latest meaningful action",
        "Current holder and branch ownership",
        "Relevant messages, commitments and existing follow-ups"
      ],
      "contacts": [
        "CS and responsible Branch Manager",
        "Merchant through CS",
        "Driver or recipient only where that contact is permitted"
      ],
      "writes": [
        "A specifically delegated address correction, follow-up or reschedule action"
      ],
      "notAllowed": [
        "Guess what starts or resets a 72-hour clock",
        "Promise delivery before a feasible agreement",
        "Treat a reschedule as completed delivery"
      ],
      "inspect": "Read the reported reason and current handling before contacting anyone again.",
      "ask": "Clarify the blocker with the appropriate authorized person.",
      "action": "Coordinate a supported next attempt or another permitted response.",
      "wait": "Follow the agreed next action and actual attempt/outcome.",
      "escalate": "No supported permitted option remains or the case needs an outside-policy decision.",
      "example": "An address-related Delay may need clarification rather than another reminder. A different reply could instead initiate cancellation approval. Candidate example to validate with staff.",
      "confirm": "Review actual delay cases, action authority, communication roles and exact definitions of both 72-hour conditions."
    },
    "cancel": {
      "title": "Track cancellation approval",
      "short": "Cancellation approval",
      "status": "pending",
      "location": "Cancel Request, merchant reply through CS and Branch Manager action",
      "description": "Candidate scope: keep the approval request and the authorized cancellation action distinct and followed up.",
      "trigger": "A Cancel Request awaits an attributable merchant decision or a required follow-on staff action.",
      "question": "Is there a valid merchant decision, and what authorized step remains?",
      "read": [
        "Request reason and current order/custody records",
        "Merchant decision through CS",
        "Current CS and Branch Manager actions"
      ],
      "contacts": [
        "Merchant through official CS coordination",
        "Responsible CS and Branch Manager"
      ],
      "writes": [
        "Record sourced approval/rejection and pending work where permitted",
        "Prepare the required Branch Manager action; no cancellation authority is assumed"
      ],
      "notAllowed": [
        "Treat silence as merchant approval",
        "Bypass merchant approval through CS",
        "Treat approved cancellation as confirmed physical return"
      ],
      "inspect": "Check the exact request, existing decision and current goods status.",
      "ask": "Obtain a decision or resolve an ambiguous approval through CS.",
      "action": "Follow the authorized branch action; rejected requests return to branch processing.",
      "wait": "Track the required response and retain subsequent return obligations.",
      "escalate": "Approval is disputed or unavailable, or goods status and the requested action conflict.",
      "example": "A merchant approves through CS, but cancellation has not yet been recorded by the Branch Manager. WASEL could follow up on that pending action without claiming the goods were returned. Candidate example.",
      "confirm": "Review approval evidence, timing, the meaning of driver return, and exact staff/system responsibilities."
    },
    "returns": {
      "title": "Follow return to merchant",
      "short": "Return follow-through",
      "status": "pending",
      "location": "Cancel unit through physical receipt by the merchant",
      "description": "Candidate scope: follow cancelled goods through the return journey without confusing a return plan with merchant receipt.",
      "trigger": "An agreed return milestone is missed or custody/receipt evidence conflicts.",
      "question": "Where are the goods supported to be, and which return obligation remains?",
      "read": [
        "Confirmed cancellation and return arrangement",
        "Cancel-unit receipt, sorting and dispatch records",
        "Available merchant receipt confirmation"
      ],
      "contacts": [
        "Cancel-unit staff",
        "Return driver or responsible operations staff",
        "Merchant through CS"
      ],
      "writes": [
        "Record supported follow-up and discrepancies",
        "Apply only expressly delegated return-record actions"
      ],
      "notAllowed": [
        "Mark Returned solely because cancellation was approved",
        "Declare receipt without the required evidence",
        "Alter settlement or move money"
      ],
      "inspect": "Check the current return stage and the evidence behind each handoff.",
      "ask": "Request the specific missing custody or merchant receipt confirmation.",
      "action": "Coordinate the supported next return step and retain unresolved quantities.",
      "wait": "Follow physical receipt and any outstanding discrepancies.",
      "escalate": "Evidence cannot establish the goods’ whereabouts or the next action exceeds authority.",
      "example": "Goods leave the cancel unit but merchant receipt is unconfirmed. WASEL could investigate the return handoff rather than close the order at dispatch. Candidate example.",
      "confirm": "Review return schedules, evidence for Returned, record access and the owner of unresolved returns."
    }
  },
  "stages": [
    {
      "id": "pickup",
      "number": "01",
      "title": "Merchant orders & pickup",
      "caption": "Merchant setup stays manual. Orders and pickup requests normally enter through the app.",
      "rows": [
        {
          "id": "merchant-setup",
          "role": "MERCHANT / CUSTOMER SERVICE",
          "title": "Set up the merchant",
          "body": "Create the profile and connect the merchant to official CS WhatsApp.",
          "manual": true
        },
        {
          "id": "order-entry",
          "role": "MERCHANT",
          "title": "Enter a customer order",
          "body": "Supply the details for each customer-specific delivery job.",
          "scope": "intake"
        },
        {
          "id": "pickup-request",
          "role": "MERCHANT",
          "title": "Request pickup",
          "body": "Request collection in the app. Future pickups can involve CS, the driver or a daily schedule."
        },
        {
          "id": "collection",
          "role": "PICKUP DRIVER",
          "title": "Collect from the merchant",
          "body": "Confirm the handoff, goods quantity and condition, and driver custody.",
          "scope": "pickup"
        }
      ]
    },
    {
      "id": "warehouse",
      "number": "02",
      "title": "Warehouse processing & routing",
      "caption": "Regional pickup reaches the collecting branch first. Baalbek is the confirmed example.",
      "rule": "No order moves without system visibility and clear zone and branch routing.",
      "rows": [
        {
          "id": "first-receipt",
          "role": "RECEIVING WAREHOUSE",
          "title": "Receive and identify the goods",
          "body": "Account for what physically arrived and match it to the relevant records.",
          "scope": "handoff"
        },
        {
          "id": "record-check",
          "role": "WAREHOUSE / DATA ENTRY",
          "title": "Order already on the system?",
          "body": "Check identity and required information before proceeding.",
          "scope": "data",
          "fork": [
            {
              "title": "Yes — use the existing record",
              "body": "Already-entered orders proceed to Operations."
            },
            {
              "title": "No — enter order data",
              "body": "Staff complete customer, address, COD, merchant, zone and phone."
            }
          ]
        },
        {
          "id": "sort-zone",
          "role": "OPERATIONS",
          "title": "Sort by destination and serving branch",
          "body": "Use the company’s confirmed coverage rules.",
          "scope": "routing",
          "fork": [
            {
              "title": "Local destination",
              "body": "Keep goods at the collecting branch.",
              "link": "branch-receipt",
              "linkText": "Continue to branch processing"
            },
            {
              "title": "Other destination",
              "body": "Send via Beirut main warehouse for sorting and onward distribution."
            }
          ]
        },
        {
          "id": "branch-transfer",
          "role": "OPERATIONS / TRANSFER",
          "title": "Transfer to the destination branch",
          "conditional": "For orders taking the onward-transfer path",
          "body": "Move orders on the planned daily or every-other-day schedule.",
          "scope": "transfer",
          "end": true
        }
      ]
    },
    {
      "id": "dispatch",
      "number": "03",
      "title": "Branch dispatch & delivery attempt",
      "caption": "These later-stage WASEL scopes are candidates for our next slide discussions.",
      "rows": [
        {
          "id": "branch-receipt",
          "role": "BRANCH MANAGER",
          "title": "Receive and scan into the branch",
          "body": "Record received orders and sort them by the branch’s delivery routes."
        },
        {
          "id": "branch-plan",
          "role": "BRANCH MANAGER",
          "title": "Prepare routes and dispatch drivers",
          "body": "Follow the route schedule and daily branch plan.",
          "scope": "dispatch"
        },
        {
          "id": "driver-holder",
          "role": "DELIVERY DRIVER",
          "title": "Driver becomes the last holder",
          "body": "The system records pickup; the driver takes custody of the dispatched order."
        },
        {
          "id": "delivery-attempt",
          "role": "DELIVERY DRIVER",
          "title": "Contact the recipient and attempt delivery",
          "body": "Record the actual outcome in the app. Each outcome follows its own path below.",
          "fork": [
            {
              "title": "Delivered",
              "link": "delivered",
              "linkText": "Delivered path"
            },
            {
              "title": "Delay + reason",
              "link": "delays",
              "linkText": "Delay path"
            },
            {
              "title": "Cancel Request",
              "link": "returns",
              "linkText": "Cancellation path"
            }
          ],
          "end": true
        }
      ]
    },
    {
      "id": "delivered",
      "number": "04",
      "title": "Delivered orders & settlement",
      "caption": "This is the delivered path, not a prerequisite for the delay or return paths.",
      "rows": [
        {
          "id": "delivered-status",
          "role": "DRIVER APP",
          "title": "Record Delivered",
          "body": "The driver’s Delivered update sends the order to Accounting."
        },
        {
          "id": "merchant-settlement",
          "role": "ACCOUNTING",
          "title": "Settle with the merchant",
          "body": "Accounting follows the agreed settlement frequency and days.",
          "end": true
        }
      ],
      "rule": "Financial execution is outside the proposed WASEL scope. No settlement or money-movement access is assumed."
    },
    {
      "id": "delays",
      "number": "05",
      "title": "Delayed orders",
      "caption": "This path starts from Delay, or from attention rules that CS uses to follow ongoing orders.",
      "rows": [
        {
          "id": "delay-reason",
          "role": "DELIVERY DRIVER",
          "title": "Record Delay and its reason",
          "body": "The order remains active; CS is notified."
        },
        {
          "id": "delay-coordination",
          "role": "CS / BRANCH MANAGER",
          "title": "Coordinate the next action",
          "body": "Reschedule, clarify an address, follow up with the customer or escalate to the branch.",
          "scope": "delay"
        },
        {
          "id": "delay-next-attempt",
          "role": "BRANCH / DRIVER",
          "title": "Continue processing and follow-up",
          "body": "Retain the order for its next supported branch or driver action.",
          "returnTo": "branch-plan",
          "returnText": "Returns to branch processing",
          "end": true
        }
      ],
      "rule": "CS follows orders more than 72 hours late and orders with no action in the last 72 hours. Exact clock definitions remain to be confirmed."
    },
    {
      "id": "returns",
      "number": "06",
      "title": "Cancellation & return to merchant",
      "caption": "Merchant approval, cancellation and physical return are separate events.",
      "rows": [
        {
          "id": "cancel-request",
          "role": "BRANCH MANAGER",
          "title": "Enter Cancel Request with a reason",
          "body": "The deck places this after the driver returns; the exact handoff needs clarification."
        },
        {
          "id": "cancel-approval",
          "role": "CS / MERCHANT / BRANCH MANAGER",
          "title": "Merchant approves through CS?",
          "body": "CS obtains the decision. The Branch Manager performs the cancellation action.",
          "scope": "cancel",
          "fork": [
            {
              "title": "No — request rejected",
              "body": "CS records the reason; the branch re-attempts delivery.",
              "link": "branch-plan",
              "linkText": "Back to branch processing"
            },
            {
              "title": "Yes — cancellation confirmed",
              "body": "Continue to the main warehouse cancel unit."
            }
          ]
        },
        {
          "id": "cancel-unit",
          "role": "MAIN WAREHOUSE CANCEL UNIT",
          "title": "Receive, sort and dispatch returns",
          "conditional": "Approved-cancellation path",
          "body": "Sort cancelled goods by merchant and arrange their physical return."
        },
        {
          "id": "returned",
          "role": "MERCHANT / RETURN OPERATION",
          "title": "Confirm receipt by the merchant",
          "body": "The order becomes Returned when the merchant receives it.",
          "scope": "returns",
          "end": true
        }
      ],
      "rule": "A cancellation request is never final until the merchant approves through CS. Evidence gaps remain unresolved rather than becoming invented receipt."
    }
  ],
  "schemaVersion": 1,
  "revision": "initial-2026-10-18",
  "page": {
    "title": "Talabetak’s workflow.",
    "accent": "WASEL’s points of action.",
    "intro": "Follow the operation. Open a scope node to inspect what WASEL can access, ask and do at that point.",
    "note": "Proposed capabilities. API access and action permissions remain to be confirmed.",
    "agentName": "WASEL",
    "agentDescription": "One continuing operations agent",
    "agentCaption": "Each connection has its own scope.",
    "footer": "Workflow: company-supplied process map, adapted with your app-intake and Baalbek routing clarification.",
    "footerNote": "“Discussed” means explored together here. It does not mean approved by Talabetak."
  }
};
