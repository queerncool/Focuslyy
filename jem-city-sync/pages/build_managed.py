from pagelib import *
SLUG = 'managed-canvas-ugc'
PILLAR_INFLUENCER_MARKETING = '6a2f0e2d9c1c48fe156a6e2d'   # same pillar as the influencer-marketing-campaign page

# Facts on this page, and where they come from:
#   - Managed from $1,500 a month plus a $1,000 setup fee, month to month, creator fees separate: confirmed by the Jem Social owner (Dec 2026).
#   - What managed covers (brief, creator search and outreach, agreements, management, content collection, monthly
#     report, one campaign manager): the managed-services proposal decks. The decks' own package sizes and prices
#     are NOT used here: managed Canvas UGC is priced as in the line above.
#   - Canvas UGC definition and the Suss figures: jem.social/case-studies/suss-canvas-ugc.
#   - $69/mo (reg. $99), 7-day free trial, funds held until approval: same wording as the other buyer pages.
BOOK = 'https://tidycal.com/bree2/jem-social-managed-services-discovery?utm_source=jem_site&amp;utm_medium=landing-page&amp;utm_campaign=managed_canvas_ugc&amp;utm_content=book_a_call'
CASE = JEM + '/case-studies/suss-canvas-ugc'
HUB = JEM + '/hire-tech-ugc-creators'
BLOG = JEM + '/blog/ugc-agency-vs-platform'

guide = (
    '<div data-rt-embed-type="true"><div id="Creators"></div></div>'
    '<h3>What Canvas UGC is</h3>'
    '<p>Canvas UGC is a creator format. A creator opens brand-new Instagram and TikTok accounts for your brand and posts about it 1 to 2 times a day, depending on the agreement. The creator is paid a base rate, for example $300, plus a CPM bonus: extra pay for every thousand views the posts get.</p>'
    '<p>That&#x27;s different from a one-off UGC video or a single sponsored post. You get a steady run of posts on accounts built around your product, and the creator earns more when the posts get seen. For how it ran at one app launch, read the ' + a(CASE, 'Suss Canvas UGC case study') + '.</p>'

    '<h3>Self-serve or managed</h3>'
    '<p>You can book Canvas UGC creators on Jem Social yourself, or Jem Social can run it for you.</p>'
    + table(['What you get', 'Self-serve', 'Managed'], [
        ['Who runs the campaign', 'You', 'Jem Social'],
        ['Finding creators', 'Post a brief and creators apply to you, or search creators yourself', 'Jem Social searches for creators and contacts them for you'],
        ['Jem Social cost', '$69/mo (reg. $99) after a 7-day free trial, billed monthly', 'From $1,500 a month, month to month, plus a $1,000 setup fee'],
        ['Creator fees', 'Separate, agreed with each creator', 'Separate, set in each creator agreement'],
    ]) +
    '<p>Self-serve suits teams that want to pick the creators themselves. Managed suits teams that want someone else to run the whole campaign.</p>'

    '<h3>What managed Canvas UGC includes</h3>'
    '<p>Jem Social&#x27;s managed service covers the work from the brief to the report:</p>'
    '<ol>'
    '<li><strong>The brief.</strong> We learn your brand, goals, audience and the look you want, then write the creator brief.</li>'
    '<li><strong>Creators.</strong> We search for Canvas UGC creators, then contact and qualify them for you.</li>'
    '<li><strong>Agreements.</strong> We book the creators and handle the agreements.</li>'
    '<li><strong>Management.</strong> We run the campaign from the brief to the posts, keep creators to their deadlines and collect the content.</li>'
    '<li><strong>Reporting.</strong> You get a monthly report on reach, engagement, conversions and content.</li>'
    '</ol>'
    '<p>You get one dedicated campaign manager. Managed starts at $1,500 a month, month to month, plus a $1,000 setup fee. Creator fees are separate.</p>'
    + cta_row(BOOK, 'Book a call &rarr;', 'Month to month, plus a $1,000 setup fee. Creator fees are separate.') +

    '<h3>What one Canvas UGC campaign did</h3>'
    '<p>Jem Social ran Canvas UGC for Suss, a dating safety web app, at its launch. Two creators opened new Instagram and TikTok accounts and posted 1 to 2 times a day.</p>'
    + table(['Measure', 'Suss, Canvas UGC'], [
        ['Creators paid', '2'],
        ['Creator pay', '$950'],
        ['Waitlist sign-ups', '1,150'],
        ['First-week sales', '$3,000'],
        ['Cost per sign-up', '$0.83'],
    ]) +
    '<p>These figures count creator pay only, so they don&#x27;t include a management or setup fee, and sales for the first week only. It was one campaign, not a promise of results. The ' + a(CASE, 'case study') + ' has the full numbers and a comparison with paid ads.</p>'

    '<h3>Run it yourself instead</h3>'
    '<p>If you&#x27;d rather choose the creators, ' + a(brief_url(SLUG), 'post a free brief') + ' and creators apply to you. Posting needs no card, and you only pay if you book creators through Jem. Or search creators yourself for $69/month, billed monthly, after a 7-day free trial. You pay through Jem Social, and the funds are held until you approve the content.</p>'
    + cta_row(brief_url(SLUG), 'Post a free brief &rarr;', 'No card needed') +

    '<h3>More guides</h3>'
    '<ul>'
    '<li>' + a(HUB, 'Hire tech UGC creators: what it costs and how to start') + '</li>'
    '<li>' + a(BLOG, 'UGC agency vs UGC platform: which one fits') + '</li>'
    '<li>' + a(JEM + '/find-influencers/best-ugc-platforms', 'Best UGC platforms') + '</li>'
    '<li>' + a(JEM + '/pricing', 'Jem Social pricing') + '</li>'
    '</ul>'
)

hero_text = (
    '<p>Jem Social can run Canvas UGC for your brand. We find and contact the creators, manage the campaign and send you a report each month. Managed starts at $1,500 a month, month to month, plus a $1,000 setup fee, and creator fees are separate. Prefer to run it yourself? Post a free brief and creators apply to you.</p>'
    + stats([('$1,500/mo', 'Managed, from. Plus $1,000 setup fee'), ('Monthly', 'Month to month, no fixed term'), ('$69/mo', 'Self-serve, after a 7-day trial')])
)

faqs = [
    ('What is managed Canvas UGC?', 'Jem Social runs Canvas UGC for you. We find and contact the creators, handle the agreements, manage the campaign and send you a monthly report. In Canvas UGC, a creator opens new Instagram and TikTok accounts for your brand and posts 1 to 2 times a day, depending on the agreement.'),
    ('How much does managed Canvas UGC cost?', 'Managed Canvas UGC from Jem Social starts at $1,500 a month, plus a $1,000 setup fee. Creator fees are separate and set in each creator agreement. Creators are paid a base rate, for example $300, plus a CPM bonus based on views.'),
    ('Is managed Canvas UGC month to month?', 'Yes. Managed Canvas UGC is month to month.'),
    ('What is the difference between managed and self-serve Canvas UGC?', 'With self-serve, you book Canvas UGC creators on Jem Social yourself: post a brief and creators apply to you, or search creators for $69/mo (reg. $99) after a 7-day free trial. With managed, Jem Social runs the campaign for you, from $1,500 a month plus a $1,000 setup fee. Creator fees are separate either way.'),
    ('What did Canvas UGC do for Suss?', 'Jem Social ran Canvas UGC for Suss, a dating safety web app, at its launch. Two creators were paid $950 in total. Suss got 1,150 waitlist sign-ups and $3,000 in sales in its first week, or $0.83 per sign-up. That counts creator pay only, and it was one campaign, not a promise of results.'),
    ('How do I get started with managed Canvas UGC?', 'Book a discovery call. We\'ll talk through your goals and whether managed or self-serve fits you better.'),
    ('Can I choose the creators myself?', 'Yes, on the self-serve route. Post a free brief and creators apply to you, or search creators on Jem Social. You pay through the platform, and funds are held until you approve the content.'),
]

fd = {
    'name': 'managed canvas ugc',
    'slug': SLUG,
    'pillar-page': PILLAR_INFLUENCER_MARKETING,
    'show-guide-section': True,
    'meta-title': 'Managed Canvas UGC: We Run It for You | Jem Social',
    'meta-description': 'Jem Social runs Canvas UGC for your brand: new Instagram and TikTok accounts, managed for you. From $1,500/month plus $1,000 setup. Creator fees separate.',
    'hero-badge': 'MANAGED CANVAS UGC',
    'hero-title': 'Managed Canvas UGC: we run it for you',
    'hero-lead': 'From $1,500 a month plus a $1,000 setup fee.',
    'hero-description': css_embed() + hero_text,
    'hero-button-1-text': 'Jump to the guide',
    'hero-stat-1-label': 'Managed Canvas UGC',
    'editors-note-content': '<p>Canvas UGC is a creator format where a creator opens new Instagram and TikTok accounts for your brand and posts 1 to 2 times a day. Managed Canvas UGC means Jem Social runs it for you, from $1,500 a month plus a $1,000 setup fee, month to month. Creator fees are separate.</p>',
    'steps-section-heading': 'Or run Canvas UGC yourself in three steps.',
    'guide-section-badge': 'MANAGED SERVICE',
    'guide-section-heading': 'How managed Canvas UGC works',
    'faq-section-heading': 'Frequently Asked Questions',
    'cta-section-heading': 'Book a call, or start with a free trial.',
    'cta-section-description': '<p>' + a(BOOK, 'Book a call') + ' to talk through managed Canvas UGC, from $1,500 a month plus a $1,000 setup fee, month to month. Or run it yourself: start a 7-day free trial ($69/month, billed monthly) and search creators by niche, city, followers and engagement.</p>',
}
finish('managed', fd, faqs, guide)
