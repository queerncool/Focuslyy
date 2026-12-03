"""Add internal links to the Hire Tech UGC Creators hub (and the Suss Canvas UGC case study) from CMS pages.
Dry run by default; pass --apply to PATCH and publish. Each page gets one short paragraph at the end of a relevant section."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import jem_sync as J
BL = '67b0d09acc5bda1c5c045715'
HUB = 'https://www.jem.social/hire-tech-ugc-creators'
CASE = 'https://www.jem.social/case-studies/suss-canvas-ugc'
h = lambda t: f'<a href="{HUB}">{t}</a>'
c = lambda t: f'<a href="{CASE}">{t}</a>'

# (collection, item id, slug, field, heading tag, heading text, new paragraph)
JOBS = [
 (BL, '6aecdf474eb54a2faaa54b91', 'ugc-agency-vs-platform', 'blog-summary', 'h2', 'Where Jem fits',
  f'<p>Marketing an app? On Jem Social you can {h("hire tech UGC creators")} yourself, and the {c("Suss case study")} shows how one app launch used Canvas UGC, where creators post daily from new accounts.</p>'),
 (BL, '6ae9e82469ed3a9e0ea42d2e', 'ugc-ads', 'blog-summary', 'h2', 'Find creators for your UGC ads on Jem',
  f'<p>If you are marketing an app or software product, see how to {h("hire tech UGC creators")} for app walkthroughs, comparison videos and before-and-after demos.</p>'),
 (BL, '6ae5e577ddc35c3d53ca54dc', 'how-to-hire-ugc-creators', 'blog-summary', 'h2', 'Step 2: Find UGC creators who fit your niche',
  f'<p>Hiring for an app or software product? Our guide to {h("hiring tech UGC creators")} covers the formats app brands book most.</p>'),
 (BL, '6ae1f2ec1e40f2a50ce50674', 'best-ugc-platforms', 'blog-summary', 'h2', 'Which platform fits which brand',
  f'<p>App and software brands can also {h("hire tech UGC creators")} directly on Jem Social.</p>'),
 (BL, '6adf497625439103c6137293', 'no-budget-for-billboards', 'blog-summary', 'h2', 'Why Influencers Scale Faster Than Ads',
  f'<p>Launching an app? Read how to {h("hire tech UGC creators")} on Jem Social, or see {c("how Suss used Canvas UGC to get 1,150 waitlist sign-ups for $950")}.</p>'),
 (J.OLD_COLL, '6aea19a2ed92cbb937691d23', 'best-ugc-platforms', 'guide-section-content', 'h3', 'Where Jem Social fits',
  f'<p>Building an app? Jem Social also has a page for {h("hiring tech UGC creators")}.</p>'),
 (J.OLD_COLL, '69dae160d69e6a2806322d75', 'tiktok-influencer-marketing', 'guide-section-content', 'h3', 'Running your first TikTok campaign',
  f'<p>Marketing an app on TikTok? See how app founders {h("hire tech UGC creators")}, and how {c("Canvas UGC")} ran daily posts on new TikTok and Instagram accounts for one launch.</p>'),
 (J.OLD_COLL, '69dae160d69e6a2806322d45', 'influencers-for-tech-startups', 'guide-section-content', None, None,
  f'<p>For app and software launches, see how to {h("hire tech UGC creators")} on Jem Social.</p>'),
 (J.OLD_COLL, '69dae160d69e6a2806322dbd', 'influencers-for-saas', 'guide-section-content', None, None,
  f'<p>For software and app launches, see how to {h("hire tech UGC creators")} on Jem Social.</p>'),
]

def insert(body, tag, heading, para):
    if tag is None:                      # end of the field
        return body.rstrip() + para
    m = list(re.finditer(rf'<{tag}[^>]*>\s*{re.escape(heading)}\s*</{tag}>', body))
    assert len(m) == 1, (heading, len(m))
    nxt = re.search(rf'<{tag}[ >]', body[m[0].end():])
    pos = m[0].end() + nxt.start() if nxt else len(body)
    return body[:pos].rstrip('\n') + para + ('\n' if body[:pos].endswith('\n') else '') + body[pos:]

apply = '--apply' in sys.argv
done = []
for coll, iid, slug, field, tag, heading, para in JOBS:
    it = J.wf('GET', f'/collections/{coll}/items/{iid}')
    old = it['fieldData'][field]
    assert HUB not in old, f'{slug} already links to the hub'
    new = insert(old, tag, heading, para)
    assert new.replace(para, '') .replace('\n', '') == old.replace('\n', ''), f'{slug}: insertion changed other text'
    print(('APPLY' if apply else 'DRY  '), slug, '| +', len(new) - len(old), 'chars | after:', re.sub(r'<[^>]+>', '', old[max(0, new.find(para) - 140):new.find(para)])[-110:].replace('\n', ' '))
    if apply:
        J.wf('PATCH', f'/collections/{coll}/items/{iid}', {'fieldData': {field: new}})
        done.append((coll, iid))
if apply:
    for coll in {c0 for c0, _ in done}:
        ids = [i for c0, i in done if c0 == coll]
        r = J.wf('POST', f'/collections/{coll}/items/publish', {'itemIds': ids})
        print('publish', coll[-6:], json.dumps(r)[:160])
