# Buyer-page builders

Scripts that build the rewritten /find-influencers/ pages. Nothing here writes to Webflow: each `build_*.py` writes
`out/<name>_patch.json` (the `fieldData` to PATCH) and `preview.js` renders it on the live template.

    cd pages && python3 build_pay.py
    NODE_PATH=$(npm root -g) node preview.js pay-influencers pay_patch.json prev_pay

The shared CSS embed is read from the live micro-influencer-platform page's `hero-description`.
`../page-backups/` holds the Webflow items as they were before a rewrite, and snapshots of pages already live.
To publish: PATCH the item with the patch, then POST `/collections/{OLD_COLL}/items/publish`. Setting `robots` to null makes a page indexable.

## New pages and drafts

`build_managed.py` builds a page that does not exist yet (managed Canvas UGC, slug `managed-canvas-ugc`). To preview a new slug,
render it on an existing live page's template:

    python3 build_managed.py
    NODE_PATH=$(npm root -g) node preview.js influencer-marketing-campaign managed_patch.json prev_managed
    python3 push_draft.py managed        # creates a DRAFT item (never publishes); rerun to update it

Publishing is a separate step, done only when the owner says to: `python3 publish_page.py managed`. (`jem_sync.publish()` targets the city-pages collection, not this one.)
