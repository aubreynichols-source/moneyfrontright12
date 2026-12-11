# Paddle setup (about 30 minutes, plus Paddle's review)

Paddle is the merchant of record: it charges the card, collects and pays sales tax worldwide, and sends you the money. You open the account yourself (identity and bank details); everything else is already wired in this repo.

Sign up: https://www.paddle.com (choose Paddle Billing). Start in the **sandbox** (a separate test mode) and go live later.

## 1. Pages Paddle checks before approving a site
Paddle reviews your website. These exist already: `/terms` (includes the refund policy), `/privacy`, the Store page with prices. Add your real contact email to `/privacy`, and make sure moneyfront.xyz is live with its own address.

## 2. Create the products and prices (Catalog > Products)
Create one product per row. Prices are in USD, one-time unless noted.

| Product | Price | Type |
|---|---|---|
| Command Pass | $4.99 | **Recurring, every 1 month** |
| Midas Collection | $19.99 | One-time |
| Plasma Ops | $5.99 | One-time |
| Fallout | $5.99 | One-time |
| Ghost Fleet | $5.99 | One-time |

Each price has an id that starts with `pri_`. Copy them.

## 3. Get the keys
- Developer tools > Authentication > **Client-side token** (starts with `test_` in sandbox, `live_` in production).
- Developer tools > Notifications > add a destination: URL `https://moneyfront.xyz/api/paddle/webhook`, event **transaction.completed**. Copy its **secret key**.
- Never put the secret key in any file or page.

## 4. Set these on Render (Environment)
```
PADDLE_ENV=sandbox            (change to production when you go live)
PADDLE_CLIENT_TOKEN=test_...
PADDLE_WEBHOOK_SECRET=pdl_ntfset_...
PADDLE_PRICES={"member":"pri_...","bundle:midas":"pri_...","bundle:plasma":"pri_...","bundle:fallout":"pri_...","bundle:ghost":"pri_..."}
```
Leave `ALLOW_TEST_PURCHASES` unset. When these are set the Store opens by itself: the Join and bundle buttons open Paddle's checkout window.

## 5. Test in sandbox
Buy the Command Pass with Paddle's test card 4242 4242 4242 4242 (any future date, any CVC). Within a few seconds the Profile shows the gold star and your ads disappear. Each monthly renewal adds 30 more days automatically.

## Known gaps
- Refunds and cancellations are not automatic yet: if you refund someone in Paddle, remove the item by hand.
- Single cosmetic items are not sold for money yet, only the membership and the four bundles.
