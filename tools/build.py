# 원래 판의 index.html에서 기록이 없는 외부 판을 만든다: python3 tools/build.py <원본.html> <만들 파일.html>
import re,sys,json
s=open(sys.argv[1],encoding='utf-8').read()
s=re.sub(r'<script(?! data-own)[^>]*>.*?</script>','',s,flags=re.S)
s=s.replace('간호학과 학생','대학생').replace('2시에 장학재단 서류','2시에 서류')
# 판 주인을 설명하는 말은 일반적인 말로 바꾼다. 하나라도 못 찾으면 멈춘다
for a,b in [('간호학과 4학년','간호학과 학생'),('책을 거의 안 읽는 20대 간호대생','책을 거의 안 읽는 사람'),('상대는 대학생이고 나중에 3교대 간호사로 일한다','상대는 앞으로 교대 근무를 할 사람이다'),('상대는 대학생이고 집과 헬스장에서 스스로 고른 운동을 한다','상대는 집과 헬스장에서 스스로 고른 운동을 한다')]:
    assert a in s,a
    s=s.replace(a,b)
d={'kind':'cc-backup','v':1,'made':0,'docs':{}}
s=re.sub(r'<title>.*?</title>','<title>컨트롤타워 (비상용)</title><meta name="robots" content="noindex,nofollow"><meta name="referrer" content="no-referrer">',s,count=1,flags=re.S)
i=s.index('</head>')
s=s[:i]+'<script type="application/json" id="offdata" data-own="">'+json.dumps(d,ensure_ascii=False)+'</script>\n'+s[i:]
open(sys.argv[2],'w',encoding='utf-8').write(s);print('만듦',len(s))
