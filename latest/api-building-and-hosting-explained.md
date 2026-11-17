# How we would build and host the API

An API is a defined way for programs to exchange information. In this case, we would
write a program that receives a request from WASEL, reads approved company data and
returns a structured answer. The API does not create facts that the source system
never saved.

This is an owner explainer. The [Talabetak request package](talabetak-build-access-package/README.md)
is separate. Nothing here selects a hosting provider or authorizes deployment.

## One request, step by step

For an invented request such as `GET /orders/ORD-TEST-1001/history`:

1. WASEL asks our service for that order's history.
2. The service checks who is calling and which records they may access.
3. It reads the relevant records through approved database access or an existing interface.
4. It translates those records into WASEL's expected format and returns JSON, a structured text format.
5. If the source is unavailable or incomplete, it returns that result explicitly.

The URL path is called an endpoint. Writing it is usually straightforward. The harder
work is understanding the source records, enforcing access and handling missing or
changing information correctly. An ordinary data-reading endpoint does not need an AI call.

## How we build it

We first inspect example records and identify where each required fact comes from.
We then write the access queries, the translation to our format, the endpoint and its
access checks. We compare responses against the company system and test failures,
updates and recovery. Finally, we deploy the program and monitor its operation.

Python with FastAPI is a plausible choice because WASEL already uses FastAPI for its
local web entry. FastAPI handles request/response routes; a server program such as
Uvicorn runs the application and listens for requests. That is a tool choice, not a
requirement from Talabetak. [FastAPI server documentation](https://fastapi.tiangolo.com/deployment/manually/).

We do not automatically need a separate public API. If only WASEL uses the company
connection, a small adapter inside WASEL could read the approved source directly.
An adapter is code that translates one system's interface into another's. A separate
service is useful when the data must stay inside Talabetak's network or several
applications need the same interface. Choose after learning the access constraints.

## Where it runs

Hosting means keeping the program running on a computer that its callers can reach.
A cloud server is a rented computer in a provider's data centre. The database and
API do not have to be on the same computer, but need an approved network connection.

| Location | How it could work | Main condition |
| --- | --- | --- |
| Talabetak infrastructure | Our service runs on a server or cloud account controlled by Talabetak, near its data | They provide the runtime, network access and a release/support arrangement |
| Approved cloud account | Our service runs on a cloud platform and connects privately to the data source | Talabetak permits that location and connection; account control and costs are agreed |
| Inside the existing WASEL deployment | A company adapter runs with WASEL, avoiding an extra network service | The WASEL host may access the source, and its access can be restricted appropriately |
| Developer laptop | Useful for development with invented/test data | It depends on the laptop, connection and running process; unsuitable as the default live host |

My provisional preference is restricted read access close to the company data,
with the fewest separate services needed. We cannot select the final arrangement
until Talabetak explains its system, network and hosting constraints.

An API can be private. Only approved callers need access. A webhook is an automatic
request one system sends to another when something happens. If Frinzo must send us
webhooks over the internet, the receiving endpoint needs a reachable HTTPS address
and verified requests. This does not require making the company database public.

## What a live setup needs

Beyond working endpoint code, someone must own:

- Hosting account, recurring costs, credentials and permitted data scope.
- Encrypted connections, access checks and provider-request verification.
- Automatic startup/restart, health checks and alerts when the service fails.
- Persistent state, backups where needed and recovery after missed updates.
- Software updates, data-format changes and support for incidents.

These are deployment concerns, distinct from writing the API routes. [FastAPI deployment concepts](https://fastapi.tiangolo.com/deployment/concepts/).
The current WASEL HTTP entry is local and uses a shared secret for channel requests;
it is not an established production company integration or a complete public deployment.

Hosting cost depends on volume, service size, storage, backups and network design.
Model, maps and messaging usage are separate costs. A meaningful estimate needs
those inputs; an endpoint count alone does not establish a budget or delivery date.

## What remains dependent on Talabetak

We can build the integration code and checks. Talabetak or its supplier still needs
to permit access, explain the records, provide the messaging connection and validate
the working rules. Exports can support development, but cannot alone provide a live
view. A read-only connection also cannot create orders or change company records.
Those later actions need supported execution paths and checks so existing business
rules, notifications and other effects are preserved.

My judgment is 8/10 for a read-only coordination connection if suitable live access,
history, messaging support and technical help exist. This is a conditional assessment,
not evidence that Talabetak can provide them. The first useful proof is a known-order
read, an observed change recovered after disconnection, and a controlled message exchange.
