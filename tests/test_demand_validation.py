import re
"""The repositioned journeys keep free routes first, without adding signup or payment routes."""
from pathlib import Path
import unittest
R=Path(__file__).resolve().parents[1]
PAY='CJ confirms fit and availability first, then sends payment details privately. Malaysia: bank transfer or DuitNow QR. Other countries: from your own Wise account or by international bank transfer.'
class DemandValidationTests(unittest.TestCase):
 def test_home_is_call_first(self):
  # Homepage Option E (CJ, 18 Dec 2026): every button goes to the private consultation on Cal.com
  s=(R/'index.html').read_text();hero=s.split('class="hero')[1].split('</section>')[0]
  self.assertIn('Request a private&nbsp;consultation',hero)
  hrefs={h for h in re.findall(r'href="([^"#][^"]*)"',s) if 'fonts.g' not in h}
  self.assertEqual(hrefs,{'https://cal.com/autismpathwaysconsulting/first-step-call','/big-reactions-quick-check','/privacy','/terms','/cancellation-policy'})
  for text in ['RM1,797','S$997','USD 697','RM57','RM350','RM1,800','One-Concern','founding live session']:self.assertNotIn(text,s)
 def test_no_retired_twelve_week_offer(self):
  for page in ['index.html','pay/index.html','terms.html']:
   s=(R/page).read_text()
   for text in ['12 weeks','Eight 60-minute','Family Playbook','home visits','3 monthly payments','Singapore and other countries: Wise']:self.assertNotIn(text,s,page)
 def test_terms_publish_no_prices(self):
  # Prices are shared on the call or in a written quote, matching /pay/ (CJ, 13 Nov 2026)
  import re
  s=(R/'terms.html').read_text()
  self.assertIsNone(re.search(r"RM ?\d|S\$ ?\d|USD ?\d",s))
  self.assertIn('CJ shares them on the call or sends your organisation a written quote',s)
 def test_programme_prices_stay_off_public_pages(self):
  # Old parents page retired 24 Dec 2026; it now sends visitors to the home page
  for page in ['pay/index.html','terms.html','index.html']:
   for price in ['RM1,797','RM4,997','RM7,997','RM4,998','RM7,998','SGD 1,800']:self.assertNotIn(price,(R/page).read_text())
 def test_retired_routes_redirect_without_forms(self):
  for page,target in [('start.html','/'),('programmes.html','/'),('services.html','/'),('parents.html','/'),('course-waitlist.html','/#advisory'),('connect/index.html','/')]:
   s=(R/page).read_text()
   self.assertIn('http-equiv="refresh" content="0; url='+target+'"',s)
   for text in ['<form','<iframe','checkout','sibforms.com']:self.assertNotIn(text,s)
  redirects=(R/'_redirects').read_text()
  for rule in ['/programmes /           301','/start      /           301','/services   /           301','/parents    /           301']:self.assertIn(rule,redirects)
  self.assertLess(redirects.index('/services'),redirects.index('/*'))
 def test_indexable_resource_and_private_fulfilment(self):
  import xml.etree.ElementTree as ET
  landing=(R/'big-reactions-quick-check.html').read_text()
  self.assertIn('content="index,follow"',landing)
  self.assertIn('noindex,nofollow',(R/'thank-you-big-reactions.html').read_text())
  urls=[x.text for x in ET.parse(R/'sitemap.xml').iter() if x.tag.endswith('}loc')]
  self.assertIn('https://autismpathwaysconsulting.com/big-reactions-quick-check',urls)
  self.assertIn('https://autismpathwaysconsulting.com/teacher-talk',urls)
  for retired in ['services','parents','start','programmes','course-waitlist','connect','thank-you-big-reactions']:
   self.assertNotIn('https://autismpathwaysconsulting.com/'+retired,urls)
