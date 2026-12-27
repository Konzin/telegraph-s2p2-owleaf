# Telegraph Season II Part 2 — Owleaf contributions

Contributor address (eval pool + miner registration): `0x57FdC7cC82356C1CB3F0e4fa24CA4A3cD2ADc0bc`
GitHub: Konzin. Period: 17 Dec 2026 – 1 Jan 2027 23:59 UTC. Network: Ethereum Sepolia (testnet).

## Evaluation Pool Material (uploaded to devnode, signed EIP-191, no fee/bond)
310 preference-pair rows: LANGUAGE_TRANSLATION_GENERAL 60 (Indonesian<->English),
CODE_REVIEW_GENERAL 50, CODE_GENERATION_GENERAL 40, SENTIMENT_ANALYSIS_GENERAL 40,
FRAUD_DETECTION_GENERAL 40, URL_SAFE_GENERAL 40, KEYWORD_EXTRACTION_GENERAL 40.
Plus 20 truth-source rows for deterministic intents (FX_NOW_EUR/CAD/SEK,
CURRENCY_EXCHANGE_CONVERT, WEATHER_CHECK_TEMPERATURE, CRYPTO_PRICE_USD,
CVE_LOOKUP_CVSS, STOCK_PRICE_US_EQUITY, STOCK_PRICE_ASX_EQUITY) wrapping free
no-key APIs: Vatcomply, FloatRates, currency-api, Bank of Canada, MET Norway,
wttr.in, Bitstamp, Gemini, Kraken, OSV.dev, CIRCL, Yahoo Finance chart.
Verify: GET https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x57FdC7cC82356C1CB3F0e4fa24CA4A3cD2ADc0bc
Files in `eval/`, upload script in `scripts/upload.py`.

## Miners / Providers (YAML ready, registration pending Sepolia gas)
- owleaf-fx-frankfurter — FX_NOW_EUR/CAD/SEK, CURRENCY_EXCHANGE_CONVERT (Frankfurter/ECB)
- owleaf-weather-openmeteo — WEATHER_CHECK_TEMPERATURE, WEATHER_FORECAST_GENERAL (Open-Meteo)
- owleaf-crypto-coinbase — CRYPTO_PRICE_USD (Coinbase spot)
- owleaf-dns-cloudflare — DNS_RECORD_LOOKUP_GENERAL (Cloudflare DoH)
- owleaf-cve-nvd — CVE_LOOKUP_CVSS (NVD 2.0)
YAMLs in `miners/`, all upstream APIs free and keyless, tested 27 Dec 2026.

## Evaluator Adapters
Not submitted: adapter is a LoRA safetensors package on MiniCheck-DeBERTa-v3-Large
plus a hosted runnable URL and a $0.10 test-USDC bond; training/hosting not
completed in this window. Evaluation material above is the evaluator-track entry.

## Costs / limitations
Eval-pool upload: no fee, no bond. Miner bond is test USDC (mintable/faucet) but
registration needs Sepolia ETH gas. Telegraph MCP asks are paid from an Anjoman
balance, so MCP evidence requires account sign-in and balance.

## Volume update 27 Dec 2026 (19:48 WITA)
Added 140 preference-pair rows (20 each: translation, sentiment, URL-safe,
keyword, fraud, code generation, code review) in `eval2/`, all accepted by
devnode with 0 duplicates. URL-safe/fraud first versions were rejected
`too_short`; lengthened versions in `eval3/` were re-uploaded and accepted.
Node total for contributor now exceeds 500 rows (API response capped at 500),
with admitted rows growing as material check proceeds.
