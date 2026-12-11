# MoneyFront

A browser territory-conquest strategy game (inspired by OpenFront.io) with SOL buy-ins, a cosmetics shop (the Hideout), and a real-world map maker.

> **Prototype.** Devnet only, not accepting real funds. Purchases in the Hideout use a test balance stored in the browser. Real payments, accounts and multiplayer need the backend.

## Run it locally

```
npm install
npm start
```

Open http://localhost:3000. `/game` is single-player, `/game?mp` joins the open multiplayer lobby,
and `/game?room=ANYCODE` is a private room you can share as a link.

`npm run dev` also turns on a testing shortcut that lets a client give itself gold. Never use it in production.

## Multiplayer

- `server.js` serves the site and runs matches over WebSockets (Socket.IO).
- `server/sim.js` loads the match rules straight out of `public/game.html` and runs them headless,
  so single-player and multiplayer always play by the same rules. `server/bridge.js` is the server's handle on a match.
- The server is the only authority: browsers send clicks as commands and draw what the server reports
  (5 updates a second, interpolated on screen). Commands are validated and rate-limited; names are sanitised.
- A lobby starts 20 s after a second player joins, or when the host presses Start. Players get 15 s to pick a start.
  A match ends at 80% of the land, last player standing, or the time limit.
- Reloading the page during a match puts you back in your seat.

Settings (environment variables): `PORT`, `MATCH_MINUTES` (15), `MAX_PLAYERS` (20), `MAX_ROOMS` (40),
`ALLOWED_ORIGINS` (comma-separated, only needed when the pages are served from another address).

Load test: `npm run loadtest -- 20 60 http://localhost:3000` (20 fake players for 60 s).
Last measured on one core: 20 players in one room, 5.6 ms per tick on average (budget 100 ms),
about 47 KB/s of updates per player before compression.

No money is handled anywhere in this code. Matches are free.

## Accounts and progress (server)

The server owns every player's progress: Credits, test SOL, owned cosmetics, what they wear, hideout levels and XP.
Pages keep a copy only for drawing; anything changed in the browser is overwritten from the server on the next load.

- Storage: SQLite, built into Node 22.13+ (`node:sqlite`, no install). File: `DATA_DIR/frontline.db` (default `./data`).
  **On Render's free plan the disk is wiped on every deploy**, so attach a persistent disk and set `DATA_DIR` to it before real players arrive.
- Sign-in: every browser gets a guest account automatically. Privy sign-in (`POST /api/auth/privy`) links to it and keeps the progress;
  set `PRIVY_APP_ID` and `PRIVY_VERIFICATION_KEY` (the public key from the Privy dashboard). Steam sign-in is not wired yet.
- The shop and hideout rules run from the same `tools/pages/skins.js` the pages use, so prices and payouts can't drift apart.
- Every Credits/SOL/XP change is written to a ledger table.
- Multiplayer rewards are worked out by the server from its own result, once per player per match. Single-player matches run in the
  browser, so the server pays them but caps them (20 a day, one per 90 seconds, at least a minute long).
- In multiplayer, what a player wears comes from their account, so nobody can show a skin they don't own.
- `ALLOW_TEST_SOL=1` lets web accounts add pretend SOL for testing. Leave it off in production.
- With no server reachable (a static host alone, or a preview), pages fall back to saving on the device and say so.

Tests: `node tests/api.test.js` (33 checks against a throwaway database).

## Provably fair

- When a lobby opens the server picks a secret seed and shows its SHA-256 hash (the "fairness lock").
- Each browser adds its own seed. Match seed = SHA-256(server secret + ":" + player seeds). It picks the map and seeds every random roll in the match.
- At the end the server publishes the secret and the full command log at `/api/match/CODE`.
- `/fair` checks the secret against the lock in the browser. `npm run verify -- https://your-server/api/match/CODE` replays the whole match and compares the final state.
- Records are saved in the SQLite database, so they survive restarts.

## Two editions: web and Steam

One codebase, one switch. `public/config.js` sets `MF_EDITION` to `'web'` or `'steam'`.

- **web**: SOL is the premium currency in the Hideout; wallet and deposit pages exist (all prototype, no real money moves).
- **steam**: the game is called **Frontline** there (set `GAME_NAME` to change it). No SOL, no wallet, no deposit or sign-in pages, no bounty copy. Cosmetics, bundles and the pass cost Credits only, earned from matches and the hideout.

```
node tools/build-steam.js https://your-multiplayer-server   # writes dist-steam/
cd steam && npm install && npm start                         # opens it as a desktop app (Electron)
```

`cd steam && npm run dist` then builds `steam/release/win-unpacked/`, the folder (with `Moneyfront.exe`) that gets uploaded to Steam.

Tested on Linux: the wrapper runs from source and as a packaged build, and loads the home page, a match and the hideout with no SOL anywhere.
The Windows build has to be made on a Windows PC; the `.exe` has not been run yet. It is not wired to Steamworks (needs a Steam app id).
Every game feature added to `public/` reaches the Steam edition on the next build.

## Deploy

Multiplayer needs a server that stays running and accepts WebSockets. **Vercel cannot run it**
(it only serves the static pages), so host the whole thing as one Node service:

- **Render**: New > Blueprint > pick this repo. `render.yaml` sets everything up.
- **Railway / Fly.io / any VPS**: use the `Dockerfile`, or run `npm ci --omit=dev && node server.js`.

Run a single instance: rooms live in memory, so several instances behind a load balancer would split players up.

If you keep the pages on Vercel anyway, single-player works there as is. For multiplayer, put the server's
address in `public/config.js` and set `ALLOWED_ORIGINS` on the server to the Vercel address.

## Pages

| URL | File | What it is |
|---|---|---|
| `/` | `public/index.html` | Home page |
| `/game` | `public/game.html` | The game (single file: map, AI, economy, military) |
| `/hideout` | `public/hideout.html` | Cosmetics shop, bundles, weekly shelf, season pass |
| `/create` | `public/create.html` | Map maker (real-world places, PNG upload, painting) |
| `/lobby`, `/leaderboard`, `/results`, `/profile`, `/withdraw`, `/deposit`, `/login`, `/settings`, `/creator`, `/admin`, `/terms`, `/math` | `public/*.html` | Site pages (some show labelled sample data) |

Handy game links: `/game?watch` runs a 3-minute AI-only war. `/game?battle` runs a 30-player bot battle where every bot builds cities, rails, ports, launchers and SAM sites and fires missiles. `/game?test` gives unlimited gold for testing (**remove before launch**).

## Source for the site pages

The site pages (everything except `game.html`, `index.html`, `login.html` and `math.html`) are generated from `tools/pages/`:

```bash
cd tools/pages
python3 p_hideout.py      # writes build/moneyfront-hideout.html
```

Copy the result to `public/<name>.html`. `skins.js` (cosmetics catalogue, prices, ownership, season pass) is shared by the Hideout page and the game; if you change it, paste the same code into `public/game.html` too.

## Private access (PIN)

Every page shows a PIN screen first (PIN `12345`, set in `tools/pages/gate.html` and at the top of the hand-made pages). The browser remembers it after one entry. It keeps casual visitors and scanners out; it is not real security, because the PIN is in the page. Search engines are told not to index the site (`noindex`).

## Before launch

- Remove the `?test` unlimited-gold shortcut.
- Move balances, purchases and pass XP to the server (they live in `localStorage` today).
- Never commit secrets (Privy app secret, API keys). Only the public Privy app ID belongs in front-end code.
- Multiplayer has no accounts yet: a player is whoever holds the browser tab. Tie seats to real logins before any money is involved.
- Real-money matches need escrow for buy-ins, server-side payouts, and a legal review of where paid matches can be offered.

## Admin dashboard and ads (added Dec 11)
- Set `ADMIN_PASSWORD` on the server, then open `/admin`. It shows live visitors, games played, accounts, members and the ad revenue you type in per day. Without the variable the dashboard is off.
- Ads: the network is Adsterra; put each page's banner key in `public/config.js` (`MF_ADS.slots`, with width and height; optional Social Bar script in `MF_ADS.script`). Nothing loads until a visitor accepts the cookie banner. Privacy policy is `/privacy` (fill in your contact email).

## Going live checklist
1. Render env: `ADMIN_PASSWORD` (dashboard), `PRIVY_*` only if you add Privy later, leave `ALLOW_TEST_SOL` and `ALLOW_TEST_PURCHASES` unset on the public site.
2. `public/config.js`: set `MF_SERVER` if the pages are not served by this Node app, `MF_COMMUNITY` (Discord link) and `MF_ADS` (your ad network script).
3. `public/ads.txt`: paste the ads.txt line Adsterra gives you. `public/privacy.html`: put your contact email in.
4. Sitemap and canonical links assume `https://moneyfront.xyz`. Search a `NOINDEX=1` env on any staging copy.

## Project status (Dec 11, 2026)

**What this is.** Moneyfront is a browser territory RTS (OpenFront-inspired). The public site is the free, ad-supported edition: no wallets, no stakes. Cosmetics cost Credits earned by playing. The Steam edition "Frontline" has no money at all. A separate real-SOL site is planned later; its pages sit in `sol-site/` (not deployed) and the two sites must never link to each other.

**Built and working**
- Game (`public/game.html`): 26 maps, NPC nations, boats, missiles, trade ports with levels 1 to 5, drones and MLRS, multiplayer through the Node server.
- Start spot: players pick a start where they like. Nothing in the game tells players where to start; working that out is part of the strategy.
- Fairness: trading with a foreign port pays both sides; the Relay cosmetic's match bonus was raised.
- Accounts: guest play, plus name and password sign-in (`/login`) that keeps guest progress. No password reset yet.
- Hideout and cosmetics shop, profile (dog-tag dossier), map creator page with the 2.5% creator earnings explanation (cosmetic sales shared by minutes played on a creator's maps; not tracked yet because community maps are not playable by others).
- Command Pass: $5 a month, gold badge, no ads (members skip the cookie banner and all ad slots).
- Admin dashboard at `/admin` (needs `ADMIN_PASSWORD`): live visitors, games, longest solo and multiplayer game, sign-ups, members, daily revenue you enter by hand.
- Production prep: loading screen to stop the unstyled flash, 404 page, `robots.txt`, `sitemap.xml`, share image, privacy and cookie policy, cookie banner.

**Ads.** The network is Adsterra. Put each page's banner key in `public/config.js` (`MF_ADS.slots`) and the ads.txt line Adsterra gives you in `public/ads.txt`. Nothing loads until the visitor accepts cookies.

**Payments (crypto).** Paddle is built (`server/paddle.js`, `PADDLE_SETUP.md`) but dormant: the owner cannot use it right now. Checkout is crypto instead (`server/crypto.js`): USDC on Solana and Litecoin, for the Command Pass (one payment, 30 days) and the bundles. Polygon (USDC or USDT) comes later.
- Set the receiving addresses in `/admin` under "Crypto payment addresses". Only public addresses are accepted; seed phrases and private keys are refused by the address check. Checkout opens as soon as one address is saved, and a coin with an empty address is off.
- How it works: the buyer picks a coin and gets an exact amount (the last four digits are a unique tag per open order) and your address. The server watches the chain (Solana RPC, litecoinspace.org, CoinGecko for the LTC price) and grants the item once a matching, confirmed payment arrives after the order was made. Orders expire after 2 hours. Wrong amounts are not credited; handle those by hand from the order list in `/admin`.
- Env (optional): `SOLANA_RPC` (the free public RPC is rate-limited; use a provider key for real traffic), `LTC_API`, `ONRAMP_URL` (the "buy crypto with a card" link on the checkout; default moonpay.com/buy).
- Tested with a fake blockchain (`node tests/crypto.test.js`, 19 checks). Not tested against the live networks from this build environment, so make one real $5 test payment of each coin before announcing.
- Heads up: this puts crypto on the free site. Check the rules and taxes where you and your buyers are (money-transmitter and sales-tax rules); I am not a lawyer or tax adviser. Refunds are manual and blockchain payments cannot be reversed.

**To do before posting content**
1. Set `ADMIN_PASSWORD` on Render. Leave `ALLOW_TEST_PURCHASES` and `ALLOW_TEST_SOL` unset.
2. Add the contact email on `/privacy` (still a placeholder).
3. Get Adsterra approved, then add banner keys and the ads.txt line.
4. Confirm the live domain. Sitemap, canonical and share tags assume `https://moneyfront.xyz`; change them if the game lives on tilewars.xyz.
5. Save your Solana and Litecoin receiving addresses in `/admin`, then make a real test payment of each.

**Known gaps and later work**
- Front page still opens every section with the same two-line heading; this is the main thing that looks machine-made.
- `math.html` lacks the loading screen and the drone and MLRS numbers.
- Not tested: a real two-player match after the coast rule, first-person view lag on phones.
- Other fairness items left open: missiles favour the attacker, late towns never pay back, spawn picks are visible to others.
- Creator earnings tracking, a real-SOL site, a Roblox port, and a password reset are all later.
- `tests/accounts-browser.test.js` is stale and fails; `tests/api.test.js` passes (33 of 33).

## Motion (public/fx.js)
Sections ease in once as you scroll, cards pick up a soft light under the pointer, buttons respond to hover and press, and the header settles on scroll. All of it is off for visitors who ask their device for reduced motion, and nothing stays hidden if the script fails.

## Front page copy (Dec 11)
Section headings were all the same big two-line stencil. The hero and "One map. One winner." keep it; Terrain, Economy, Map maker and the closing call use quieter one-sentence headings (`h2.quiet`, `h2.soft` in `index.html`). Returning players (saved Credits on the device) see a "Welcome back" line under the hero buttons.

## Retention and typefaces (Dec 11)
- **Daily supply drop** (`POST /api/daily`, `public/retain.js`): free Credits once per UTC day, on a 7-day ladder (50, 60, 75, 90, 110, 130, 200). Missing a day starts it again. Claimed on the server, so it cannot be farmed from the browser. Shown on the Hideout and Profile pages; the home page mentions it to returning players. Test: `node tests/daily.test.js`.
- **Next unlock**: the cheapest cosmetic you don't own yet, with a progress bar of your Credits toward it (Hideout, Profile, and the match-result screen).
- **Match-result screen**: "Rematch" on the same map, "New map", and after a win a link to try the next AI difficulty. No strategy tips: players work that out themselves.
- **Typefaces** (`public/type.js`): six sets (field, stencil, editorial, poster, dispatch, archive). Open any page with `?fonts` to get a picker; your choice applies to your own browser only. To make it the site default, set `window.MF_TYPE` in `public/config.js`. "Hide" removes the picker.
