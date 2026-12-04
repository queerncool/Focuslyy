"""Publish a page that push_draft.py created. Only run when the owner has said to publish.

    python3 publish_page.py managed

Note: jem_sync.publish() targets the city-pages collection (COLL), not this one (OLD_COLL).
"""
import sys
from pagelib import SP, J

name = sys.argv[1]
iid = open(SP + f'{name}_id.txt').read().strip()
r = J.wf('POST', f'/collections/{J.OLD_COLL}/items/publish', {'itemIds': [iid]})
print(r)
