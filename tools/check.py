# 외부 판이 인터넷 없이 열리고, 적고, 내보내고, 백업을 넣을 수 있는지 본다. 모두 통과하면 끝에 OK, 아니면 종료 코드 1
import sys,json,re,os,glob
from playwright.sync_api import sync_playwright
f=os.path.abspath(sys.argv[1]);s=open(f,encoding='utf-8').read();bad=[]
def ok(n,c):
    print('통과' if c else '실패',n);c or bad.append(n)
m=re.search(r'id="offdata"[^>]*>(.*?)</script>',s,re.S);ok('기록이 비어 있음',bool(m) and json.loads(m[1])['docs']=={})
ok('검색에 안 잡히게 함','noindex' in s)
exe=next((p for p in['/usr/bin/google-chrome','/usr/bin/chromium',*glob.glob('/opt/pw-browsers/chromium*/chrome-linux*/chrome')] if os.path.exists(p)),None)
bk={'kind':'cc-backup','v':1,'made':1798000000000,'docs':{'tasks/t1':{'title':'시험 할 일','area':'toeic','date':None,'min':None,'status':'todo','by':'me','made':1},'me/money/accts/a1':{'name':'시험 통장','kind':'bank','bal':100000,'at':1,'on':'2026-12-23','made':1},'me/money':{'budget':1000000,'mstart':1,'from':'2026-12-01'}}}
open('/tmp/bk-test.json','w').write(json.dumps(bk,ensure_ascii=False))
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':exe} if exe else {}));c=b.new_context(viewport=dict(width=390,height=850),timezone_id='Asia/Seoul',locale='ko-KR',accept_downloads=True);c.set_offline(True);q=c.new_page();er=[];q.on('pageerror',lambda e:er.append(str(e)[:200]))
    q.goto('file://'+f);q.wait_for_timeout(800);ok('열림',q.is_visible('#offbar') and not q.is_visible('#state'))
    q.set_input_files('#bkfile','/tmp/bk-test.json');q.wait_for_timeout(500);ok('백업 넣기','까지의 기록' in q.inner_text('#offt'))
    q.fill('#addtext','외부 판 시험');q.press('#addtext','Enter');q.wait_for_timeout(400);q.reload();q.wait_for_timeout(700);ok('적은 것이 남음','외부 판 시험' in q.inner_text('main'))
    with q.expect_download() as d:q.click('#offout')
    d.value.save_as('/tmp/out-test.json');ok('내보내기',len(json.load(open('/tmp/out-test.json'))['log'])==1)
    for h in['mind','act','ideabank','money','papers']:q.evaluate('h=>location.hash=h',h);q.wait_for_timeout(300);ok('창 '+h,len(q.inner_text('main'))>150 and q.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    q.evaluate("location.hash='money'");q.wait_for_timeout(300);ok('돈 기록 보임','시험 통장' in q.inner_text('main'));ok('화면 오류 없음',not er);er and print(er)
    b.close()
print('OK' if not bad else '실패: '+', '.join(bad));sys.exit(1 if bad else 0)
