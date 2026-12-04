"""Create (or update) a buyer page as a DRAFT item in the /find-influencers/ collection. Never publishes.

    python3 push_draft.py managed          # reads out/managed_patch.json, remembers the item id in out/managed_id.txt

Publishing is a separate, explicit step (jem_sync.publish([id])) done only after the owner says to.
"""
import json, os, sys
from pagelib import SP, J

name = sys.argv[1]
patch = json.load(open(SP + f'{name}_patch.json'))['fieldData']
idfile = SP + f'{name}_id.txt'

if os.path.exists(idfile):
    iid = open(idfile).read().strip()
    cur = J.wf('GET', f'/collections/{J.OLD_COLL}/items/{iid}')
    # PATCH only the fields that are in the patch; keep the item's draft state as it is
    r = J.wf('PATCH', f'/collections/{J.OLD_COLL}/items/{iid}', {'fieldData': patch})
    print('updated', iid, '| isDraft', r.get('isDraft'), '| was draft', cur.get('isDraft'))
else:
    body = {'isArchived': False, 'isDraft': True, 'fieldData': {k: v for k, v in patch.items() if v is not None}}
    r = J.wf('POST', f'/collections/{J.OLD_COLL}/items', body)
    iid = r['id']
    open(idfile, 'w').write(iid)
    print('created draft', iid, '| isDraft', r.get('isDraft'), '| slug', r['fieldData']['slug'])
