// Site settings. This file is the only difference between the web edition and the Steam edition.
// MF_SERVER: where the multiplayer server lives. Leave empty when the same Node server (server.js) serves this site.
//   If the pages are hosted somewhere static (for example Vercel), put the server's address here,
//   e.g. 'https://moneyfront-server.onrender.com', and add this site's address to ALLOWED_ORIGINS on the server.
// MF_EDITION: 'free', 'steam' or 'web'.
//   'free'  the public, ad-supported site: no SOL, no wallets, no stakes. Cosmetics cost Credits.
//   'steam' the same rules, trimmed to the pages the desktop build ships (tools/build-steam.js sets this).
//   'web'   turns the SOL shop prices and the stakes preview back on. Only for the separate real-SOL site.
window.MF_SERVER = '';
window.MF_EDITION = 'free';
// MF_COMMUNITY: a Discord invite or waitlist link (must start with https://). When set, the front page and the
//   end-of-match screen show a "Join the community" button. Leave empty to hide it.
window.MF_COMMUNITY = '';
// MF_ADS: Adsterra. Leave empty until the account is approved; nothing loads without it.
//   script: optional https URL of an Adsterra Social Bar script (loaded after the visitor accepts cookies)
//   slots:  one banner per page name (home, lobby, leaderboard, store, profile): { key: 'banner key from Adsterra', w: 728, h: 90 }
window.MF_ADS = { script: '', slots: {} };
// MF_TYPE: the site's typeface set: 'field' (default), 'stencil', 'editorial', 'poster', 'dispatch' or 'archive'.
//   Open any page with ?fonts to try them; the picker tells you which line to put here.
window.MF_TYPE = 'field';
