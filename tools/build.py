# 원래 판의 index.html에서 기록이 없는 외부 판을 만든다: python3 tools/build.py <원본.html> <만들 파일.html>
import re,sys,json
s=open(sys.argv[1],encoding='utf-8').read()
s=re.sub(r'<script(?! data-own)[^>]*>.*?</script>','',s,flags=re.S)
s=s.replace('간호학과 학생','대학생').replace('2시에 장학재단','2시에 서류 내기')
d={'kind':'cc-backup','v':1,'made':0,'docs':{}}
s=re.sub(r'<title>.*?</title>','<title>내 컨트롤센터 (비상용)</title><meta name="robots" content="noindex,nofollow"><meta name="referrer" content="no-referrer">',s,count=1,flags=re.S)
i=s.index('</head>')
s=s[:i]+'<script type="application/json" id="offdata" data-own="">'+json.dumps(d,ensure_ascii=False)+'</script>\n'+s[i:]
open(sys.argv[2],'w',encoding='utf-8').write(s);print('만듦',len(s))
