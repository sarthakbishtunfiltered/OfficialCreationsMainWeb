# Official Creations: backend specification (not built yet)

The website is static. Everything below needs a small server and real credentials. Until `api.base_url` in `site.config.json` is set, the forms fall back to email and checkout shows no payment button.

## Rules the backend must enforce
- Never trust prices from the browser. Look up price by `category` + `service` in the server's own copy of the catalogue (`site.config.json` > `catalogue`).
- A purchase is `paid` only after the payment system verifies it server-to-server. No simulated payments.
- Google credentials live only in server environment variables. Nothing in the frontend.
- No customer accounts. Guest checkout only.

## Endpoints
| Method | Path | Purpose |
|---|---|---|
| GET | /availability?date=YYYY-MM-DD | Free consultation slots from Google Calendar (respect configured hours and duration) |
| POST | /consultations | Re-check the slot, create Calendar event with Google Meet, write Sheets row, send emails |
| POST | /consultations/{id}/cancel, /reschedule | Cancellation and rescheduling |
| POST | /purchases | Create a pending purchase, return `{ "purchase_id", "payment_url" }` (URL on pay.officialcreations.online only) |
| POST | /payments/verified | Called by the payment system. Verifies, marks paid, emails, updates Sheets |

`POST /consultations` body (sent by the site today when the API is set): name, email, phone, business, website, category, requirements, preferred_datetime (local, `YYYY-MM-DDTHH:MM`), timezone, type (`consultation` or `quotation`).
`POST /purchases` body: name, email, phone, business, category, service, requirements, terms_accepted.

## Google Sheets: "Official Creations – Business Management Database"
- Consultations: Consultation ID, Customer Name, Email, Phone, Business Name, Interested Category, Requirements, Meeting Date, Meeting Time, Google Calendar Event ID, Google Meet Link, Consultation Status, Booking Date
- Purchases: Purchase ID, Customer Name, Email, Phone, Business Name, Category, Selected Service, Price, Payment Status, Payment Reference, Purchase Status, Purchase Date
- Transactions: Transaction ID, Purchase ID, Amount, Payment Method, Payment Status, Payment Reference, Transaction Date
- Quotations: Quotation ID, Customer Name, Email, Category, Project Description, Quoted Amount, Approval Status, Payment Status, Created Date

## Calendar and email
- Event title: `OC Free Consultation – [Customer Name]`; description holds name, email, business, category, requirements, phone; Meet link generated; customer invited.
- Gmail API emails: "Official Creations – Your Free Consultation Is Confirmed!" (after the event exists), "Official Creations – Purchase Confirmed!" (only after verified payment), internal notices for new consultations, purchases, quotations and cancellations.

## Needed from you before this can be built
1. Where the backend will run (free tier is fine) and the domain, e.g. api.officialcreations.online.
2. Google Cloud project with Calendar, Sheets and Gmail APIs enabled, and a service account or OAuth credentials.
3. Availability rules (days, hours, meeting length) and whether the billing frequency is one-time or recurring.
4. The refund and cancellation policy text (`policies` in `site.config.json`).
5. A decision on who the legal seller is while OC is unregistered. Taking payments should wait for this.
