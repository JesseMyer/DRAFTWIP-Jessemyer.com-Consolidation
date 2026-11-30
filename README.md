# DRAFTWIP: jessemyer.com consolidation

One static site that replaces the Squarespace jessemyer.com and bio.jessemyer.com.

- `site/` is the deployable output. Cloudflare Workers static assets serve this folder as is (see wrangler.jsonc).
- `_build/` holds the generator and its helpers. It is not deployed.

`site/_redirects` carries the old Squarespace URLs as 301s. `site/_headers` sets security and cache headers.

## Rebuild

`_build/run.sh` builds the site (pages, icons, social images, descriptions). `_build/deploy.py` then writes the Pages package with extensionless URLs.

The contact email link is off unless `CONTACT_EMAIL` is set in the environment at build time. LinkedIn is the stated contact method.
