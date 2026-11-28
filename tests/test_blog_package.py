import json,unittest,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];B="{http://www.google.com/2005/gml/b}"
class BlogPackageTests(unittest.TestCase):
 def test_travelpayout_catalog(self):
  d=json.loads((ROOT/"data/travelpayout-partners.json").read_text());self.assertEqual(len(d["partners"]),40);self.assertEqual(d["sourceInventory"]["excludedEntries"],3);self.assertFalse(any("gigsky" in (p["name"]+p["shortUrl"]).lower() for p in d["partners"]))
 def test_amazon_catalog(self):
  d=json.loads((ROOT/"data/amazon-picks.json").read_text());self.assertEqual(len(d["products"]),6);self.assertEqual(len({p["url"] for p in d["products"]}),6)
 def test_blog1_required_includables_and_share_disabled(self):
  root=ET.fromstring((ROOT/"blogger/theme/TRTT-Voyage-Diamond-Horizon.xml").read_text())
  blog=root.find(".//"+B+"widget[@id='Blog1']")
  ids={x.attrib["id"] for x in blog.findall(B+"includable")}
  self.assertTrue({"main","post","postsLoop","comments","pagination","feedLinks","status-message","nextprev","postMetadataJSON","commentForm"}.issubset(ids))
  settings=blog.find(B+"widget-settings")
  vals={x.attrib.get("name"):(x.text or "").strip() for x in settings.findall(B+"widget-setting")}
  self.assertEqual(vals.get("showShareButtons"),"false")
 def test_theme_widget_ids(self):
  root=ET.fromstring((ROOT/"blogger/theme/TRTT-Voyage-Diamond-Horizon.xml").read_text());ids=[x.attrib["id"] for x in root.findall(".//"+B+"widget")];self.assertEqual(len(ids),20);self.assertEqual(len(ids),len(set(ids)))
 def test_catalog_urls_are_rendered(self):
  t=(ROOT/"blogger/pages/travel-booking.html").read_text();a=(ROOT/"blogger/pages/amazon-picks.html").read_text()
  for p in json.loads((ROOT/"data/travelpayout-partners.json").read_text())["partners"]:self.assertIn(p["shortUrl"],t)
  for p in json.loads((ROOT/"data/amazon-picks.json").read_text())["products"]:self.assertIn(p["url"],a)
 def test_affiliate_rel_attributes(self):
  for f in ("travel-booking.html","amazon-picks.html"):
   raw=(ROOT/"blogger/pages"/f).read_text();self.assertIn('rel="sponsored nofollow noopener noreferrer" target="_blank"',raw)
 def test_static_pages_no_script(self):
  for f in (ROOT/"blogger/pages").glob("*.html"):
   raw=f.read_text().lower();self.assertNotIn("<script",raw);self.assertNotIn("onclick=",raw)
 def test_footer_excludes_unapproved_social_and_personal_data(self):
  raw=(ROOT/"blogger/theme/TRTT-Voyage-Diamond-Horizon.xml").read_text().lower()
  for bad in ("facebook.com","linkedin.com/in/","+39","engrtaher2017@gmail.com"):self.assertNotIn(bad,raw)
 def test_draft_script_is_draft_only(self):
  raw=(ROOT/"scripts/create_blogger_html_draft.py").read_text();self.assertIn("isDraft=True",raw);self.assertNotIn("posts().publish",raw)
if __name__=="__main__":unittest.main()
