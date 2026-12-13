# Mermaid Recipes

Starting points for each common diagram. Replace the example content; keep the
structure, the caption, and the accessibility lines where the diagram type
supports them.

## Process or activity (flowchart with swimlanes)

```mermaid
flowchart LR
  accTitle: Refund approval flow
  accDescr: A customer requests a refund, support checks eligibility, finance pays out or the request is rejected.
  subgraph customer [Customer]
    request([Request refund])
  end
  subgraph support [Support]
    check{Eligible?}
    reject[Reject with reason]
  end
  subgraph finance [Finance]
    pay[Pay out]
  end
  request --> check
  check -->|yes| pay
  check -->|no| reject
```
*Caption: who acts at each step of a refund.*

## Interaction over time (sequence)

```mermaid
sequenceDiagram
  accTitle: Checkout with payment provider
  accDescr: The web app asks the API to check out; the API charges the provider and confirms or rolls back.
  participant web as Web app
  participant api as Checkout API
  participant pay as Payment provider
  web->>api: POST /checkout
  api->>pay: charge(amount)
  alt payment accepted
    pay-->>api: success
    api-->>web: 201 Created
  else payment declined
    pay-->>api: declined
    api-->>web: 402 Payment Required
  end
```
*Caption: what happens between clicking "Pay" and seeing the result.*

## Lifecycle (state)

```mermaid
stateDiagram-v2
  accTitle: Order lifecycle
  accDescr: An order is created, paid, then fulfilled; unpaid orders expire.
  [*] --> Created
  Created --> Paid: payment succeeds
  Created --> Expired: 15 min without payment
  Paid --> Fulfilled: items shipped
  Fulfilled --> [*]
  Expired --> [*]
```
*Caption: the states an order can be in and what moves it.*

## Data (ER)

```mermaid
erDiagram
  CUSTOMER ||--o{ ORDER : places
  ORDER ||--|{ ORDER_LINE : contains
  PRODUCT ||--o{ ORDER_LINE : "appears in"
  ORDER {
    string id PK
    string customer_id FK
    datetime created_at
  }
```
*Caption: the entities behind an order.*

## System context (flowchart, portable)

```mermaid
flowchart LR
  accTitle: Shop system context
  accDescr: Customers and staff use the shop system, which depends on a payment provider and an email service.
  customer([Customer])
  staff([Staff])
  subgraph system [Shop system]
    shop[Shop]
  end
  pay[[Payment provider]]
  mail[[Email service]]
  customer -->|browses and orders| shop
  staff -->|manages catalogue| shop
  shop -->|charges cards| pay
  shop -->|sends receipts| mail
```
*Caption: who and what the system talks to.*

## Containers (flowchart with boundaries)

```mermaid
flowchart LR
  accTitle: Shop containers
  accDescr: A web app calls an API, which uses a database and a queue consumed by a worker.
  customer([Customer])
  subgraph shop [Shop system]
    web["Web app (SPA)"]
    api["API service"]
    worker["Background worker"]
    db[(Orders DB)]
    queue[(Job queue)]
  end
  customer --> web
  web -->|HTTPS/JSON| api
  api -->|reads and writes| db
  api -->|enqueues jobs| queue
  queue -->|delivers jobs| worker
  worker -->|updates| db
```
*Caption: the deployable parts of the system and how they connect.*

## C4 context (experimental; when the team requires C4 notation)

```mermaid
C4Context
  title Shop system context
  Person(customer, "Customer", "Buys products")
  System(shop, "Shop", "Sells products online")
  System_Ext(pay, "Payment provider", "Charges cards")
  Rel(customer, shop, "Browses and orders")
  Rel(shop, pay, "Charges cards", "HTTPS")
```
*Caption: the shop and its neighbours, in C4 notation.*

Mermaid's C4 layout follows statement order and its styling is fixed. If the
result is cramped, reorder statements or fall back to the flowchart version.
