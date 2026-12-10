"""The repositioned journeys keep free routes first, without adding signup or payment routes."""
from pathlib import Path
import unittest
R=Path(__file__).resolve().parents[1]
PAY='CJ confirms fit and availability first, then sends payment details privately. Malaysia: bank transfer or DuitNow QR. Other countries: from your own Wise account or by international bank transfer.'
class DemandValidationTests(unittest.TestCase):
 def test_home_is_call_first(self):
  s=(R/'index.html').read_text();hero=s.split('id="home"')[1].split('</section>')[0]
  self.assertIn('Same meltdown, every day?',hero)
  # Homepage rebuild (CJ, 10 Dec 2026): proof line under the headline, one Book button per section
  self.assertIn('18 families helped since 2016',hero)
  self.assertIn('On Google Meet</span> · <span class="h-nowrap">Camera off is fine</span> · <span class="h-nowrap">Nothing to pay',hero)
  self.assertEqual(hero.count('href="/go/first-step-call">Get one step to try: <span class="h-nowrap">free 15-min call'),1)
  self.assertEqual(s.count('<section '),6)
  self.assertEqual(s.count('<a class="h-btn" href="/go/first-step-call">Get one step to try: <span class="h-nowrap">free 15-min call</span></a>'),7)
  self.assertNotIn('data-reveal',s)
  self.assertNotIn('data-cal-inline',s)
  self.assertIn('class="h-bar"',s)
  # Home page visits and booking clicks are counted by homepage.js (site metrics); keep it loaded
  self.assertIn('homepage.js',s)
  for text in ['Tell me one hard moment','We look at what may be behind it','You leave with one step to try','Meltdowns after school','4 online sessions over 10 to 12 weeks','My child already sees an OT and a speech therapist. Can you help?','Home Plan and Team Coordination','APC works with you, not instead of the therapists your child is already seeing.','Parent-reported. Every family is different.','I confirm fit first, then share fees privately. Nothing is paid before your first session.','href="/big-reactions-quick-check">free Quick Check']:self.assertIn(text,s)
  # No price on the call-first home page
  for text in ['RM1,250','RM710','RM530','extra sessions, then a full refund','RM1,797','S$997','USD 697','RM57','RM350','RM1,800','One-Concern','founding live session']:self.assertNotIn(text,s)
 def test_no_retired_twelve_week_offer(self):
  for page in ['index.html','parents.html','pay/index.html','terms.html']:
   s=(R/page).read_text()
   # The 9 Dec 2026 programme runs 4 sessions over 10 to 12 weeks; the retired 8-session offer stays out
  for text in ['coaching','6 weeks','Home Support','Eight 60-minute','Family Playbook','home visits','3 monthly payments','Singapore and other countries: Wise']:self.assertNotIn(text,s,page)
 def test_terms_publish_no_prices(self):
  # Prices are shared on the call or in a written quote, matching /pay/ (CJ, 13 Nov 2026)
  import re
  s=(R/'terms.html').read_text()
  self.assertIsNone(re.search(r"RM ?\d|S\$ ?\d|USD ?\d",s))
  self.assertIn('CJ shares them on the call or sends your organisation a written quote',s)
 def test_parent_route_order_and_offer_details(self):
  s=(R/'parents.html').read_text()
  # Pattern Finder and Pattern Session sections stay in the source but hidden during the freeze (CJ, 11 Nov 2026)
  for i in ['pattern-finder','pattern-session']:self.assertIn('<section hidden class="demand-section" id="'+i+'"',s)
  ids=[s.index('id="'+i+'"') for i in ['home-support','quick-check','pattern-finder','pattern-session','parent-questions','first-step-call']]
  self.assertEqual(ids,sorted(ids))
  for text in ['On Etsy','Live online group','Coming soon. Dates go to Quick Check email subscribers first.','Fees are shared privately, before you decide. Nothing is paid before your first session.','4 online sessions over 10 to 12 weeks','Get one step to try: free 15-min call',PAY]:self.assertIn(text,s)
  promises=s[s.index('class="parent-promises"'):s.index('id="pattern-finder"')]
  for text in ['What you can count on','Every session','Ends with a one-page plan','48 hours','Your written plan after the last session','7 days','To tell CJ session 1 is not right, and pay nothing']:self.assertIn(text,promises)
  # Full inclusions live in one FAQ answer (CJ, 11 Nov 2026: the long lists looked messy)
  faq=s[s.index('id="parent-questions"'):]
  for text in ['A weekly WhatsApp check-in between sessions, and a settling month after.','up to 2 more sessions at no cost','in English or Bahasa Malaysia']:self.assertIn(text,faq)
  # The Home Support price is shared on the call, not on any public page
  for page in ['parents.html','pay/index.html','terms.html','index.html']:
   for price in ['RM1,797','RM4,997','RM7,997','RM4,998','RM7,998','SGD 1,800']:self.assertNotIn(price,(R/page).read_text())
  for text in ['<form','parent-strategy-session','/pay/350','One-Concern','RM350','Founding Live Session','/connect']:self.assertNotIn(text,s)
 def test_retired_routes_redirect_without_forms(self):
  for page,target in [('start.html','/'),('programmes.html','/'),('services.html','/parents'),('course-waitlist.html','/parents#home-support'),('connect/index.html','/parents')]:
   s=(R/page).read_text()
   self.assertIn('http-equiv="refresh" content="0; url='+target+'"',s)
   for text in ['<form','<iframe','checkout','sibforms.com']:self.assertNotIn(text,s)
  redirects=(R/'_redirects').read_text()
  for rule in ['/programmes /           301','/start      /           301','/services   /parents    301']:self.assertIn(rule,redirects)
  self.assertLess(redirects.index('/services'),redirects.index('/*'))
 def test_indexable_resource_and_private_fulfilment(self):
  import xml.etree.ElementTree as ET
  landing=(R/'big-reactions-quick-check.html').read_text()
  self.assertIn('content="index,follow"',landing)
  self.assertIn('noindex,nofollow',(R/'thank-you-big-reactions.html').read_text())
  urls=[x.text for x in ET.parse(R/'sitemap.xml').iter() if x.tag.endswith('}loc')]
  self.assertIn('https://autismpathwaysconsulting.com/big-reactions-quick-check',urls)
  self.assertIn('https://autismpathwaysconsulting.com/teacher-talk',urls)
  for retired in ['services','start','programmes','course-waitlist','connect','thank-you-big-reactions']:
   self.assertNotIn('https://autismpathwaysconsulting.com/'+retired,urls)
