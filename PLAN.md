# Marketplace: sprint plan

Status: **approved**. Sprint 0 is in progress.

## How we work

One real day is one sprint, treated as a one-week cycle.

| Part of the "week" | What happens |
|---|---|
| Monday: plan | Pick the sprint's items and confirm what "done" means for each |
| Tuesday to Wednesday: develop | One item at a time, each on its own branch with its own pull request (PR) |
| Thursday: test | Unit tests, sceptic review, break test, then PR review. Declined PRs go back for a fix, at most 3 times, then to you |
| Friday: deploy and review | Merge one PR at a time, retest, deploy, smoke test. You try the result and say what to change |

Rules:

- An item is done only when its checks pass, it is deployed, and its "done when" line is true.
- Unfinished items move to the next sprint. We do not stretch the day or skip tests.
- New ideas go to the backlog, not into the current sprint.
- The first three sprints build the foundation and the pipeline, so they use only the parts that exist so far.

## Decided

- **One seller:** the website itself. No seller accounts, split orders or payouts.
- **Public GitHub repo.**
- **Technology:** two apps in one repo.
  - `backend/`: FastAPI (Python), PostgreSQL, SQLAlchemy, and Alembic for database changes. It only serves data and holds every rule about prices, stock and access.
  - `frontend/`: Next.js (React, TypeScript). One app for both the shop and the admin, sharing the same components. Shop pages are rendered on the server so search engines can read them.
  - The front end's types are generated from the backend, so a mismatch between the two fails the checks.
  - Both are served under one domain, and logins use secure cookies that page scripts cannot read.
- **Database hosting:** Neon (PostgreSQL), free plan, Frankfurt.
- **Local development:** PostgreSQL 17 installed on the PC. Neon is only for the deployed site.
- **Our own admin**, built in Sprint 5 and extended by each later sprint that needs it.
- **Retail/wholesale switch** on the site, working like this:
  - Everyone can see and use both modes, guests included. Visitors start in retail. The switch is in the header and their choice is remembered.
  - Each product is sold in retail, wholesale or both, with its own price in each. Wholesale can have a minimum quantity. Both modes share the same stock.
  - Each mode lists only its own products. A direct link to a product from the other mode says so and offers to switch.
  - Each discount belongs to one mode only. No discount covers both modes or depends on the other one.
  - Each mode has its own delivery methods, prices and conditions. Wholesale is expected to use only the cargo services of postal companies.
  - An order is either retail or wholesale, never a mix. Switching with items in the cart shows the new prices and any problems before anything changes.
  - The server checks prices and minimums. The switch alone never decides what someone pays.

## Assumptions to confirm

| Topic | Assumed | Decide before |
|---|---|---|
| App hosting | Google Cloud Run in Belgium for both apps. Low limit on running copies, a $1 budget alert, old app versions deleted automatically | Sprint 2 |
| Where agents run | On the PC, through the Claude app | Sprint 2 |
| Image storage | Cloudflare R2, free up to 10 GB | Sprint 2 |
| Look and feel | Not chosen. Needs sites you like and dislike, a name, and real content | Sprint 3 |
| What is sold | Physical goods with limited stock | Sprint 4 |
| Country and currency | Ukraine, hryvnia | Sprint 4 |
| Language | One, not chosen | Sprint 3 |
| Discounts | A percentage or fixed amount off a product or category, with optional start and end dates. If several apply, the customer gets the best one; they do not add up | Sprint 6 |
| Delivery companies | Not chosen. Prices entered by hand in the admin, not fetched live from the postal company | Sprint 8 |
| Payments | LiqPay, test mode only. Stripe does not list Ukraine. Check first that LiqPay gives test keys without a registered business | Sprint 10 |
| Launch | A public demo: test payments, no real sales, clearly labelled as a demo | Sprint 14 |

## Sprints

### Sprint 0: Foundation
**Goal:** a working backend whose tests run on every PR.

- [ ] 0.1 Create the public repo, invite the bot, leave out secrets and local files
- [ ] 0.2 FastAPI project with PostgreSQL, database migrations, settings read from the environment, and a health check
- [ ] 0.3 Automatic checks on every PR: tests, code style, secret scan, vulnerable dependency scan
- [ ] 0.4 Branch rules: no direct pushes to `main`, checks and a fresh approval required

**Done when:** a PR with a failing test cannot be merged.

### Sprint 1: Front-end foundation
**Goal:** the front end and backend work together.

- [ ] 1.1 Next.js project with TypeScript, code style and unit tests, checked on every PR
- [ ] 1.2 Types and API client generated from the backend
- [ ] 1.3 First page that shows real data from the backend, with loading and error states
- [ ] 1.4 Browser tests that run both apps together, used for every buying step later

**Done when:** changing a backend field without updating the front end fails the PR.

### Sprint 2: Pipeline
**Goal:** one small change travels from idea to live site through every stage.

- [ ] 2.1 Development, testing and deployment folders, each with its own skills
- [ ] 2.2 Agents: developer, sceptic, breaker, PR reviewer, PR fixer, deployer
- [ ] 2.3 Reviewer can approve or decline under a separate GitHub identity
- [ ] 2.4 Deploy both apps together to the test site, smoke test, and roll both back if it fails

**Done when:** one good PR goes live, one deliberately bad PR is declined, fixed and then goes live, and one broken deploy rolls itself back.

### Sprint 3: Design
**Goal:** a look you chose, not a default one.

- [ ] 3.1 Design brief: audience, feeling, references, real content
- [ ] 3.2 Two or three different homepage directions; you pick one
- [ ] 3.3 Write the choice down as design rules in `DESIGN.md`
- [ ] 3.4 Shared components and layout: header with the retail/wholesale switch, footer, navigation, buttons, forms, error pages

**Done when:** you approve the homepage on phone and desktop, and the full Impeccable scan has no unexplained findings.

### Sprint 4: Products and categories
**Goal:** visitors can browse what is for sale.

- [ ] 4.1 Categories, including subcategories
- [ ] 4.2 Products: sold in retail, wholesale or both; price per mode; wholesale minimum; description, images, stock, weight and package size, visible or hidden
- [ ] 4.3 API, category pages and product pages
- [ ] 4.4 Working retail/wholesale switch on category and product pages
- [ ] 4.5 Sample data for development and tests

**Done when:** sample products appear in the right categories, a hidden one cannot be opened by its link, and each mode shows only its own products and prices.

### Sprint 5: Admin
**Goal:** you can run the catalogue without touching code.

- [ ] 5.1 Staff login with secure sessions, protected forms and limits on repeated attempts. Customer accounts reuse this in Sprint 11
- [ ] 5.2 First admin account created by a command on the server, never through the website
- [ ] 5.3 Admin layout: navigation, lists with search and page numbers, forms with clear errors
- [ ] 5.4 Manage categories and products, including prices, stock and which modes they are sold in
- [ ] 5.5 Image upload that accepts only real images within a size limit
- [ ] 5.6 Record of who changed what

**Done when:** you add a product with photos and it appears in the right mode and category, and without a staff login, no admin page opens and the backend refuses every admin request, even when sent directly.

### Sprint 6: Search, filters and discounts
**Goal:** visitors can find a specific product quickly and see the right price for it.

- [ ] 6.1 Search by name and description
- [ ] 6.2 Filter by category, price and availability, using the prices of the current mode
- [ ] 6.3 Sorting and page numbers
- [ ] 6.4 Helpful empty results, page titles and a sitemap for search engines
- [ ] 6.5 Discounts per mode, managed in the admin, with the old and new price shown

**Done when:** search, filters, sorting and page numbers work together, the link can be shared, and a retail discount never changes a wholesale price or the other way round.

### Sprint 7: Cart
**Goal:** anyone can collect products without an account.

- [ ] 7.1 Add, change quantity, remove
- [ ] 7.2 Cart is kept between visits for guests
- [ ] 7.3 Stock limits, and a clear message when a price or stock level changes
- [ ] 7.4 Totals calculated on the server only
- [ ] 7.5 Wholesale minimums, and switching mode with items already in the cart

**Done when:** the cart cannot hold more than is in stock, and changing the page in the browser cannot change a price or get wholesale prices below the minimum quantity.

### Sprint 8: Delivery
**Goal:** every cart gets the right delivery options and prices.

- [ ] 8.1 Delivery methods per mode, with prices, areas covered and limits on weight and size
- [ ] 8.2 Delivery screens in the admin
- [ ] 8.3 Options and prices worked out from the cart's mode, weight, size and address
- [ ] 8.4 Clear message when nothing can deliver the cart

**Done when:** a wholesale cart is offered only wholesale delivery methods, and a cart over a method's limits is never offered that method.

### Sprint 9: Guest checkout
**Goal:** a guest can place an order, not yet paid.

- [ ] 9.1 Checkout: contact details, address, delivery method, summary
- [ ] 9.2 Orders keep their own copy of product names, prices, discounts, delivery cost, address and whether they are retail or wholesale
- [ ] 9.3 Hold stock for unpaid orders and release it after a time limit
- [ ] 9.4 Private link where a guest can view the order

**Done when:** two people buying the last item at the same moment produce exactly one order, and nobody can open another person's order.

### Sprint 10: Payments
**Goal:** orders are paid, in test mode.

- [ ] 10.1 LiqPay's own payment page, so card details never reach our server
- [ ] 10.2 Order is marked paid only by LiqPay's signed confirmation, after checking the signature, amount and order
- [ ] 10.3 Repeated, late, failed and abandoned payments
- [ ] 10.4 Order confirmation email

**Done when:** a repeated confirmation never creates a second order or email, and a failed payment releases the stock.

### Sprint 11: Customer accounts
**Goal:** returning customers buy faster and see their orders.

- [ ] 11.1 Build on the staff login: register, confirm email, log in, log out, reset password, with limits on repeated attempts
- [ ] 11.2 Saved addresses, used at checkout
- [ ] 11.3 Order history
- [ ] 11.4 Guest cart joins the account cart at login
- [ ] 11.5 Past guest orders attach to an account only after its email is confirmed

**Done when:** guest checkout still works unchanged, a customer can see only their own data, and a customer login never opens the admin.

### Sprint 12: Running orders
**Goal:** you can handle an order from payment to doorstep.

- [ ] 12.1 Order statuses: paid, packed, sent, delivered, cancelled, refunded
- [ ] 12.2 Tracking number and "sent" email
- [ ] 12.3 Cancellations and full or partial refunds, with stock returned when chosen
- [ ] 12.4 Order screens in the admin: list, details, and a retail or wholesale filter

**Done when:** impossible steps, such as refunding twice, are refused.

### Sprint 13: Hardening
**Goal:** safe and quick enough for real customers.

- [ ] 13.1 Security review of the whole site
- [ ] 13.2 Accessibility and phone check of the full buying journey
- [ ] 13.3 Speed check with a realistic number of products and visitors
- [ ] 13.4 Error alerts, database backups and a practised restore
- [ ] 13.5 Customer data: export, deletion, and how long it is kept

**Done when:** no serious findings are open, and a backup has been restored successfully.

### Sprint 14: Demo launch
**Goal:** anyone can try the whole shop, and nobody can mistake it for a real one.

- [ ] 14.1 Clear demo notice on every page and at checkout
- [ ] 14.2 Short privacy page, and demo orders and accounts deleted after a set time
- [ ] 14.3 Final products and content, test data removed
- [ ] 14.4 Free web address with a secure connection, and email sending
- [ ] 14.5 Full test of the public site: one retail and one wholesale order, paid in test mode and refunded

**Done when:** both orders complete, and you can complete them yourself on a phone.

Selling for real later would need live payments, a registered business, checked legal pages and a review of hosting limits.

## Backlog (not planned)

Reviews and ratings, wishlists, discount codes typed in at checkout, discounts across both modes, live delivery prices from postal companies, several wholesale price levels by quantity, paying by invoice, product variants such as size and colour, several currencies or languages, sales reports, mobile app.
