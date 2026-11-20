from pathlib import Path
import html, re

ROOT = Path(__file__).resolve().parents[1]
def key(path):
    return "doc-" + path.replace("/", "-").replace(".", "-")
def inline(value):
    value=html.escape(value)
    def link(match):
        title,target=match.groups()
        if target.endswith('.md'):
            return '<a href="#'+key(target)+'">'+title+'</a>'
        return title+' ('+target+')'
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)',link,value)
def render(text):
    result=[];table=[]
    def flush():
        if not table:return
        rows=[line.strip().strip('|').split('|') for line in table]
        result.append('<div class="table-wrap"><table><thead><tr>'+''.join('<th>'+inline(x.strip())+'</th>' for x in rows[0])+'</tr></thead><tbody>')
        for row in rows[2:]:
            result.append('<tr>'+''.join('<td>'+inline(x.strip())+'</td>' for x in row)+'</tr>')
        result.append('</tbody></table></div>');table.clear()
    for line in text.splitlines():
        if line.startswith('|'):table.append(line);continue
        flush()
        if not line.strip():continue
        if line.startswith('#'):
            level=min(len(line)-len(line.lstrip('#'))+1,6)
            result.append(f'<h{level}>'+inline(line.lstrip('#').strip())+f'</h{level}>')
        elif line.startswith('- '):result.append('<p class="item">'+inline(line[2:])+'</p>')
        else:result.append('<p>'+inline(line)+'</p>')
    flush();return '\n'.join(result)
paths=[ROOT/'README.md',ROOT/'profile.md',ROOT/'skills.md']
for folder in ['projects','experience','research','activities']:
    paths.extend(sorted((ROOT/folder).glob('*.md')))
paths.extend([ROOT/'achievements.md', ROOT/'CHECKLIST.md', ROOT/'START_HERE.md'])
sections=[]
for p in paths:
    name=p.relative_to(ROOT).as_posix()
    sections.append('<section id="'+key(name)+'">'+render(p.read_text(encoding='utf-8'))+'</section>')
css="""*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#f5f4ef;color:#182a3a;font-family:system-ui,'Noto Sans KR',sans-serif;line-height:1.8}header,main{max-width:1120px;margin:auto;padding:28px}header{padding-top:52px}header small{color:#566777;letter-spacing:.12em}header h1{font-size:36px;margin:8px 0}section{background:white;padding:30px;margin:0 0 24px;border:1px solid #dce2e4;border-radius:12px;scroll-margin-top:16px}h2{font-size:25px}h3{font-size:19px;margin-top:28px}h4{font-size:16px}a{color:#126b72;text-underline-offset:4px}p{overflow-wrap:anywhere}.item{border-left:3px solid #d8e7e4;padding-left:13px;margin:10px 0}.table-wrap{overflow-x:auto}table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:left;vertical-align:top;border-bottom:1px solid #dce2e4;padding:12px;min-width:110px}th{background:#edf3f2}@media(max-width:650px){header,main{padding:16px}section{padding:20px}header h1{font-size:29px}}@media print{body{background:white}section{border:0;border-radius:0;break-before:page}.table-wrap{overflow:visible}th,td{min-width:0}}"""
page='<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>이나은 | 경험 기록</title><style>'+css+'</style></head><body><header><small>CAREER ARCHIVE</small><h1>이나은 · 경험 기록</h1><p>프로젝트, 연구, 활동을 모은 원문 기반 초안</p></header><main>'+''.join(sections)+'</main></body></html>'
out=ROOT/'docs/index.html';out.parent.mkdir(exist_ok=True);out.write_text(page,encoding='utf-8')
print(out)
