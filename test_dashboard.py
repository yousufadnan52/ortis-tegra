from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w in [1366,375]:
  t=b.new_page(viewport={'width':w,'height':900});t.set_default_timeout(2000);err=[];t.on('pageerror',lambda e:err.append(str(e)));t.set_content(open('index.html').read())

  before=t.inner_text(".findings");print(before);t.click("text=21D");assert before!=t.inner_text(".findings")
  t.locator("nav button").nth(4).click();t.locator("summary").nth(1).click();assert "shares ×" in t.inner_text("main")
  t.locator("nav button").nth(3).click();t.click(".cta");assert "now match" in t.inner_text("main")
  t.locator('nav button').nth(2).click()
  print(err,t.inner_text('.metrics'))
  assert t.evaluate("document.body.scrollWidth<=innerWidth")
  t.select_option('select',index=1)
  print(t.inner_text('.metrics'))
  t.fill('#from','2025-03-03');t.fill('#to','2025-05-30');t.click('.cta')
  assert t.locator('.tiles button').count()==3
  print(t.inner_text('.tiles'),t.inner_text('.grid'))
  assert t.evaluate("""Math.abs([...document.querySelectorAll('.tiles b')].reduce((v,n)=>v*(1+parseFloat(n.textContent)/100),1)-1-parseFloat(document.querySelector('.grid b').textContent)/100)<.0002""")
  t.locator('nav button').nth(1).click();t.select_option('#f1',label='Financials');t.select_option('#f2',label='EUR');assert t.locator('tbody tr').count()==1
  assert not err,err
