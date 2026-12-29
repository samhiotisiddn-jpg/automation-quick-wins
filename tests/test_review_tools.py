import json, unittest, tempfile, subprocess, sys
from pathlib import Path
import review_tools as r

def message(subject, body):
    return ("From: buyer@example.invalid\nTo: owner@example.invalid\nSubject: "+subject+"\nContent-Type: text/plain; charset=utf-8\n\n"+body).encode()

def session(**overrides):
    x=dict(id="demo-1",payment_link="plink_demo",status="complete",payment_status="paid",currency="aud",amount_total=9700,line_items=[{"price":{"id":"price_demo"},"quantity":1}])
    x.update(overrides); return x

class ReviewTest(unittest.TestCase):
    def test_reply_question(self): self.assertEqual(r.classify_email(message("Question","Can you explain pricing?")),"enquiry")
    def test_reply_optout(self): self.assertEqual(r.classify_email(message("Re: quote","Please unsubscribe me. I was interested.")),"opt_out")
    def test_reply_not_interested(self): self.assertEqual(r.classify_email(message("Re: quote","Not interested thanks.")),"declined")
    def test_reply_quote_history(self): self.assertEqual(r.classify_email(message("Re: hello","Thanks.\n> Could you send a quote?")),"review")
    def test_reply_does_not_use_sender(self): self.assertEqual(r.classify_email(b"From: quote@example.invalid\nSubject: hello\n\nThanks"),"review")
    def test_email_oversize(self): self.assertEqual(r.classify_email(b'x'*(r.MAX_EMAIL+1)),"review")
    def test_paid_exact(self): self.assertEqual(r.assess_checkout(session(),"plink_demo","price_demo",9700,"aud"),"paid_candidate")
    def test_unpaid_complete(self): self.assertEqual(r.assess_checkout(session(payment_status="unpaid"),"plink_demo","price_demo",9700,"aud"),"hold")
    def test_wrong_price(self): self.assertEqual(r.assess_checkout(session(line_items=[{"price":{"id":"price_other"},"quantity":1}]),"plink_demo","price_demo",9700,"aud"),"hold")
    def test_wrong_amount(self): self.assertEqual(r.assess_checkout(session(amount_total=99000),"plink_demo","price_demo",9700,"aud"),"hold")
    def test_wrong_currency(self): self.assertEqual(r.assess_checkout(session(currency="usd"),"plink_demo","price_demo",9700,"aud"),"hold")
    def test_wrong_link(self): self.assertEqual(r.assess_checkout(session(payment_link="plink_other"),"plink_demo","price_demo",9700,"aud"),"hold")
    def test_extra_item(self): self.assertEqual(r.assess_checkout(session(line_items=[{"price":{"id":"price_demo"},"quantity":1},{"price":{"id":"other"},"quantity":1}]),"plink_demo","price_demo",9700,"aud"),"hold")
    def test_incomplete_line_items(self): self.assertEqual(r.assess_checkout(session(line_items={"data":[{"price":{"id":"price_demo"},"quantity":1}],"has_more":True}),"plink_demo","price_demo",9700,"aud"),"hold")
    def test_same_id_conflict(self):
        self.assertEqual(r.checkout_summary([session(),session(amount_total=1)],"plink_demo","price_demo",9700,"aud"),{"paid_candidate":0,"hold":0,"conflict":1,"invalid":0})
    def test_exact_replay(self):
        self.assertEqual(r.checkout_summary([session(),session()],"plink_demo","price_demo",9700,"aud")["paid_candidate"],1)
    def test_partial_fetch(self):
        with self.assertRaises(ValueError):r.sessions_from_export({"data":[session()],"has_more":True})
    def test_pm2_status_only(self):
        x=r.pm2_summary([{"name":"a","pm_id":1,"pm2_env":{"status":"online","secret":"never-output"}},{"name":"b","pm_id":2,"pm2_env":{"status":"stopped","secret":"never-output"}}]); self.assertEqual(x,{"online":1,"needs_review":1,"unknown":0})
    def test_pm2_unknown(self): self.assertEqual(r.pm2_summary([{}]),{"online":0,"needs_review":0,"unknown":1})
    def test_roi(self): self.assertAlmostEqual(r.capacity_value(80,12,5,35,0)["net_monthly"],326.66666667)
    def test_roi_negative(self): self.assertLess(r.capacity_value(80,5,12,35,10)["net_monthly"],0)
    def test_invalid_roi(self):
        for v in [-1,float("nan"),float("inf")]:
            with self.assertRaises(ValueError):r.capacity_value(v,12,5,35,0)
    def test_cli_rejects_partial(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"x.json";p.write_text(json.dumps({"data":[session()],"has_more":True}))
            proc=subprocess.run([sys.executable,"review_tools.py","checkout",str(p),"--link","plink_demo","--price","price_demo","--amount","9700"],capture_output=True,text=True)
            self.assertNotEqual(proc.returncode,0)
            self.assertNotIn("paid_candidate",proc.stdout)

if __name__=="__main__": unittest.main()
