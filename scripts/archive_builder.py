"""Build the agent HTML, file map and manifest using Python's standard library."""
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit
import argparse
import base64
import hashlib
import html
import json
import posixpath
import re
import sys
import unicodedata

# Accept ordinary destinations, spaces inside <...>, and one level of balanced
# parentheses. All consumers share this parser so validation and HTML agree.
LINK_RE = re.compile(r'(!?)\[([^\]\n]*)\]\(\s*(<[^>\n]+>|[^()\n]*(?:\([^()\n]*\)[^()\n]*)*)\s*\)')

def link_target(value):
    value = value.strip()
    return value[1:-1] if value.startswith('<') and value.endswith('>') else value

def iter_links(text):
    code_spans = [(m.start(),m.end()) for m in re.finditer(r'(`+)(.*?)\1',text,flags=re.S)]
    for match in LINK_RE.finditer(text):
        if not any(start <= match.start() < end for start,end in code_spans):
            yield match

ROOT = Path(__file__).resolve().parents[1]
GENERATED = {'FILE_MAP.md', 'manifest.json', 'docs/index.html'}
CONTROL = [
    ('guide:agents', 'instructions', 'AGENTS.md'),
    ('guide:readme', 'index', 'README.md'),
    ('guide:memory', 'context', 'memory.md'),
    ('guide:checklist', 'checklist', 'CHECKLIST.md'),
    ('guide:start', 'workflow', 'START_HERE.md'),
    ('guide:editing', 'workflow', 'EDITING.md'),
    ('guide:project-template', 'template_not_experience', 'templates/project.md'),
    ('guide:sources', 'source_index', 'sources/README.md'),
    ('guide:outputs', 'output_guidance', 'outputs/README.md'),
]
SOURCES = json.loads((ROOT/'sources/registry.json').read_text(encoding='utf-8'))
SOURCE_BY_ID = {source['source_id']:source for source in SOURCES}
if len(SOURCE_BY_ID) != len(SOURCES):
    raise ValueError('Duplicate source_id in source registry')
SOURCE = SOURCE_BY_ID['portfolio-001']
CONTROL += [('evidence:'+source['source_id'], 'evidence_review_not_experience', source['canonical_path'])
            for source in SOURCES if source.get('kind') == 'github_repository_review']

def read(path):
    return (ROOT/path).read_text(encoding='utf-8')

def digest(data):
    return hashlib.sha256(data).hexdigest()

def dump(data):
    return json.dumps(data, ensure_ascii=False, indent=2)+'\n'

def metadata(text):
    if not text.startswith('---\n'):
        return {}, text
    header, separator, body = text[4:].partition('\n---\n')
    if not separator:
        raise ValueError('Unclosed metadata')
    values = {}
    for line in header.splitlines():
        if not line.strip():
            continue
        key, separator, value = line.partition(':')
        key = key.strip()
        if not separator or key in values:
            raise ValueError('Invalid metadata: '+line)
        values[key] = json.loads(value.strip())
    return values, body.lstrip('\n')

def anchor(record_id):
    return re.sub(r'[^a-z0-9-]+', '-', record_id.lower()).strip('-')

def title(body):
    return next((line[2:].strip() for line in body.splitlines() if line.startswith('# ')), 'Untitled')

def collect():
    entries = []
    for ident, kind, path in CONTROL:
        _, body = metadata(read(path))
        entries.append({'record_id': ident, 'record_type': kind, 'canonical_path': path,
                        'title': title(body), 'verification_status': 'not_applicable',
                        'source_ids': [], 'source_pages': [], 'body': body, 'is_fact_record': False})
    excluded = {row[2] for row in CONTROL} | GENERATED
    paths = [p for p in ROOT.glob('*.md') if p.name not in excluded]
    for folder in ['projects', 'research', 'experience', 'activities']:
        paths.extend((ROOT/folder).rglob('*.md'))
    for p in sorted(paths):
        path = p.relative_to(ROOT).as_posix()
        meta, body = metadata(read(path))
        for field in ['record_id', 'record_type', 'verification_status', 'source_ids', 'source_pages']:
            if field not in meta:
                raise ValueError(f'Missing metadata {field}: {path}')
        if not all(isinstance(meta[k], str) and meta[k] for k in ['record_id','record_type','verification_status']):
            raise ValueError('Invalid record metadata: '+path)
        if not isinstance(meta['source_ids'], list) or not isinstance(meta['source_pages'], list):
            raise ValueError('Source metadata must be arrays: '+path)
        if set(meta['source_ids'])-set(SOURCE_BY_ID):
            raise ValueError('Unregistered source: '+path)
        if meta['source_pages'] and SOURCE['source_id'] not in meta['source_ids']:
            raise ValueError('PDF pages require portfolio-001: '+path)
        if any(type(n) is not int or not 1 <= n <= SOURCE['page_count'] for n in meta['source_pages']):
            raise ValueError('Invalid source page: '+path)
        entries.append({**meta, 'canonical_path': path, 'title': title(body), 'body': body, 'is_fact_record': True})
    locations = {}
    for row in entries:
        locations.setdefault(row['record_id'], []).append(row['canonical_path'])
    locations.setdefault('guide:file-map', []).append('FILE_MAP.md [generated]')
    duplicates = {ident:paths for ident,paths in locations.items() if len(paths)>1}
    if duplicates:
        lines = ['Duplicate record_id:']
        for ident,paths in sorted(duplicates.items()):
            lines.append('  '+ident)
            lines.extend('    - '+path for path in paths)
        lines.append('Copies of the same experience: merge edits into the canonical file, then remove the redundant copy.')
        lines.append('Different experiences: give only the NEW experience a distinct record_id.')
        lines.append('All file paths above are relative to the repository root.')
        raise ValueError('\n'.join(lines))
    ids = list(locations)
    anchors = [anchor(ident) for ident in ids]
    if not all(anchors) or len(anchors) != len(set(anchors)):
        raise ValueError('Invalid or colliding HTML anchors')
    return entries

def inputs():
    result = {}
    for p in sorted(ROOT.rglob('*')):
        if not p.is_file():
            continue
        path = p.relative_to(ROOT).as_posix()
        if path in GENERATED or '__pycache__' in p.parts or '.git' in p.parts or path.endswith('.pyc'):
            continue
        # Finder uploads may omit dotfiles; they are not archive content inputs.
        if any(part.startswith('.') for part in p.relative_to(ROOT).parts):
            continue
        if path.startswith('outputs/') and path != 'outputs/README.md':
            continue
        if p.is_symlink():
            raise ValueError('Input must not be a symbolic link: '+path)
        result[path] = digest(p.read_bytes())
    return result

def missing_sections(body):
    result, heading = [], '본문'
    for line in body.splitlines():
        if line.startswith('#'):
            heading = line.lstrip('#').strip()
        if any(token in line for token in ['확인 필요','미기재','미측정','추가 확인']):
            result.append({'section_title': heading, 'text': line.lstrip('- ').strip()})
    return result

def manifest_for(entries, hashes):
    build_id = digest(json.dumps({'schema_version': 2, 'inputs': hashes}, sort_keys=True, ensure_ascii=False).encode())
    rows = []
    for item in entries:
        rows.append({**{k:v for k,v in item.items() if k != 'body'},
                     'html_anchor': anchor(item['record_id']),
                     'html_path': 'docs/index.html#'+anchor(item['record_id']),
                     'sha256': hashes[item['canonical_path']],
                     'missing_sections': missing_sections(item['body']) if item['is_fact_record'] else [],
                     'media': media_descriptors(item['body'],item['canonical_path'])})
    rows.insert(3, {'record_id':'guide:file-map','record_type':'generated_index','canonical_path':'FILE_MAP.md',
                    'title':'파일 지도','verification_status':'not_applicable','source_ids':[],'source_pages':[],
                    'is_fact_record':False,'html_anchor':'guide-file-map',
                    'html_path':'docs/index.html#guide-file-map','sha256':None,'missing_sections':[]})
    return {'schema_version':2,'repository':'THENAEUN/naeun_career','build_id':build_id,
            'build_id_kind':'sha256_of_generation_inputs_not_git_commit','path_base':'repository_root','path_separator':'/',
            'entrypoints':{'instructions':'AGENTS.md','overview':'README.md','context':'memory.md','file_map':'FILE_MAP.md',
                           'machine_index':'manifest.json','html':'docs/index.html','html_start_anchor':'agent-start'},
            'read_order':['AGENTS.md','README.md','memory.md','FILE_MAP.md','relevant_fact_records_and_sources'],
            'authority':{'facts':'canonical Markdown and referenced source evidence','memory':'context_only_not_evidence',
                         'html':'generated_snapshot','outputs':'generated_drafts_excluded_from_fact_retrieval'},
            'exclusions':['outputs/** (except outputs/README.md guidance)'],
            'sources':[{**source,'sha256':hashes[source['canonical_path']],
                        'size_bytes':(ROOT/source['canonical_path']).stat().st_size}
                       for source in SOURCES],
            'records':rows,'generation_inputs':hashes,'generated_files':sorted(GENERATED),
            'missing_images':[{'record_id':row['record_id'],'document_path':row['canonical_path'],
                               'image_path':image['canonical_path'],'alt':image['alt']}
                              for row in rows for image in row.get('media',[])
                              if image.get('availability')=='missing']}

def file_map(manifest):
    lines = ['# 파일 지도','','자동 생성 파일입니다. 모든 경로는 저장소 루트 기준입니다. 대소문자를 유지합니다.',
             '', '## 읽는 순서', '1. [AGENTS.md](AGENTS.md)', '2. [README.md](README.md)',
             '3. [memory.md](memory.md)', '4. 현재 파일 지도 또는 [manifest.json](manifest.json)',
             '5. 필요한 원본 기록과 출처 자료', '', '## 기록별 위치',
             '| 고유 ID | 역할 | 원본·안내 경로 | HTML 위치 |', '|---|---|---|---|']
    for row in manifest['records']:
        path = row['canonical_path']
        lines.append(f"| {row['record_id']} | {row['record_type']} | [{path}]({path}) | [HTML]({row['html_path']}) |")
    lines += ['', '## 근거 자료', '| 출처 ID | 경로 | 근거 범위 |', '|---|---|---|']
    for row in manifest['sources']:
        path = row['canonical_path']
        scope = str(row['page_count'])+'쪽 PDF' if row.get('page_count') else 'GitHub 고정 커밋 정적 확인'
        lines.append(f"| {row['source_id']} | [{path}]({path}) | {scope} |")
    lines += ['', '## 생성·작성 결과 구분',
              '- `docs/index.html`: 안내와 경험 원본 본문을 합친 읽기 스냅샷',
              '- `manifest.json`: 같은 입력의 ID·경로·출처·SHA-256 정보',
              '- `scripts/build_html.py`: HTML·manifest·파일 지도를 함께 재생성',
              '- `outputs/`: 지원처별 생성 초안. 기본 경험 검색에서 제외',
              '', '## 동기화 식별자', '생성 입력 묶음 ID(깃 커밋 번호가 아님):', manifest['build_id'],
              '', '원본 변경 후 `python3 scripts/build_html.py`를 실행하고 생성 파일을 함께 반영합니다.']
    return '\n'.join(lines)+'\n'

def resolve(source, target):
    target = link_target(target)
    url = urlsplit(target)
    if url.scheme:
        if url.scheme not in {'http','https','mailto'}:
            raise ValueError('Unsupported URL scheme: '+target)
        return target, 'external'
    if target.startswith('/') or url.netloc:
        raise ValueError('Ambiguous root-absolute path: '+target)
    decoded = unquote(url.path)
    if decoded.startswith('/') or '\\' in decoded:
        raise ValueError('Ambiguous local path: '+target)
    path = posixpath.normpath(posixpath.join(posixpath.dirname(source),decoded)) if decoded else source
    if path == '..' or path.startswith('../'):
        raise ValueError('Link escapes repository: '+target)
    # macOS often stores Hangul as decomposed Unicode. Match equivalent local
    # names while preserving the actual spelling in the generated file map.
    current = ROOT
    for part in path.split('/'):
        exact = current/part
        if exact.exists():
            current = exact
            continue
        matches = [p for p in current.iterdir()
                   if unicodedata.normalize('NFC',p.name) == unicodedata.normalize('NFC',part)] if current.is_dir() else []
        if len(matches) > 1:
            raise ValueError('Ambiguous Unicode filename: '+target)
        current = matches[0] if matches else exact
    path = current.relative_to(ROOT).as_posix()
    return path, url.fragment

def validate_links(documents):
    missing = []
    for source, body in documents.items():
        visible = re.sub(r'```.*?```','',body,flags=re.S)
        for match in iter_links(visible):
            image, _, target = match.groups()
            # Missing images remain visible as placeholders; document links stay strict.
            if image:
                continue
            path, fragment = resolve(source,target)
            if fragment != 'external' and path not in GENERATED and not (ROOT/path).is_file():
                missing.append(f'  {source} -> {link_target(target)} (resolved: {path})')
    if missing:
        raise ValueError('Missing targets:\n'+'\n'.join(missing))

def basic_inline(text):
    text = html.escape(text)
    text = re.sub(r'`([^`]+)`',r'<code>\1</code>',text)
    return re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',text)

IMAGE_TYPES = {'.png':'image/png','.jpg':'image/jpeg','.jpeg':'image/jpeg',
               '.webp':'image/webp','.gif':'image/gif'}

def image_info(alt, target, source):
    path, fragment = resolve(source,target)
    if fragment == 'external':
        if urlsplit(path).scheme not in {'http','https'}:
            raise ValueError('Image URL must use HTTP or HTTPS: '+target)
        return {'kind':'image','alt':alt,'external_url':path,'embedded_in_html':False,
                'availability':'external_not_checked'}
    mime = IMAGE_TYPES.get(Path(path).suffix.lower())
    if not mime:
        raise ValueError('Use PNG, JPEG, WebP or GIF for images: '+target)
    if not (ROOT/path).is_file():
        return {'kind':'image','alt':alt,'canonical_path':path,'mime_type':mime,
                'sha256':None,'size_bytes':None,'embedded_in_html':False,
                'availability':'missing'}
    data = (ROOT/path).read_bytes()
    return {'kind':'image','alt':alt,'canonical_path':path,'mime_type':mime,
            'sha256':digest(data),'size_bytes':len(data),'embedded_in_html':True,
            'availability':'available'}

def media_descriptors(body, source):
    body = re.sub(r'```.*?```','',body,flags=re.S)
    return [image_info(match.group(2),match.group(3),source)
            for match in iter_links(body) if match.group(1)]

def image_markup(alt, target, source):
    info = image_info(alt,target,source)
    if info.get('availability') == 'missing':
        path = html.escape(info['canonical_path'],quote=True)
        return ('<span class="missing-image" role="note" data-missing-image="true" '
                'data-source-path="'+path+'">사진 연결 확인 필요: <code>'+path+'</code>'
                '<br>사진 파일이 없거나 경로·파일명이 일치하지 않습니다.</span>')
    if info['embedded_in_html']:
        data = base64.b64encode((ROOT/info['canonical_path']).read_bytes()).decode('ascii')
        src = 'data:'+info['mime_type']+';base64,'+data
        location = 'data-source-path="'+html.escape(info['canonical_path'],quote=True)+'"'
    else:
        src = info['external_url']
        location = 'data-source-url="'+html.escape(src,quote=True)+'"'
    return '<img src="'+html.escape(src,quote=True)+'" alt="'+html.escape(alt,quote=True)+'" '+location+' loading="lazy" decoding="async">'

def inline(text, source, anchors):
    result, last = [], 0
    for match in iter_links(text):
        result.append(basic_inline(text[last:match.start()]))
        image, label, target = match.groups()
        if image:
            result.append(image_markup(label,target,source))
            last = match.end()
            continue
        path, fragment = resolve(source,target)
        if fragment == 'external': href = path
        elif path == 'docs/index.html': href = '#'+(fragment or 'agent-start')
        elif path in anchors: href = '#'+anchors[path]
        else: href = '../'+quote(path,safe='/')+('#'+fragment if fragment else '')
        result.append('<a href="'+html.escape(href,quote=True)+'">'+basic_inline(label)+'</a>')
        last = match.end()
    result.append(basic_inline(text[last:]))
    return ''.join(result)

def render(body, source, anchors):
    lines, result, i = body.splitlines(), [], 0
    while i < len(lines):
        line = lines[i]
        image_line = LINK_RE.fullmatch(line.strip())
        if line.startswith('```'):
            code = []; i += 1
            while i < len(lines) and not lines[i].startswith('```'):
                code.append(lines[i]); i += 1
            if i >= len(lines): raise ValueError('Unclosed code fence: '+source)
            result.append('<pre><code>'+html.escape('\n'.join(code))+'</code></pre>')
        elif image_line and image_line.group(1):
            _,alt,target = image_line.groups()
            result.append('<figure>'+image_markup(alt,target,source)+'<figcaption>'+basic_inline(alt or target)+'</figcaption></figure>')
        elif line.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                cells = lines[i].strip()[1:]
                if cells.endswith('|'):
                    cells = cells[:-1]
                rows.append([x.strip() for x in cells.split('|')]); i += 1
            if len(rows)<2 or not all(re.fullmatch(r':?-+:?',x) for x in rows[1]):
                raise ValueError('Invalid Markdown table: '+source)
            if any(len(row)!=len(rows[0]) for row in rows):
                raise ValueError('Inconsistent Markdown table: '+source)
            result.append('<div class="table-wrap"><table><thead><tr>'+''.join('<th>'+inline(x,source,anchors)+'</th>' for x in rows[0])+'</tr></thead><tbody>')
            for row in rows[2:]:
                result.append('<tr>'+''.join('<td>'+inline(x,source,anchors)+'</td>' for x in row)+'</tr>')
            result.append('</tbody></table></div>'); continue
        elif re.match(r'^(?:- |\d+\. )',line):
            ordered = bool(re.match(r'\d+\. ',line))
            pattern = r'^\d+\. ' if ordered else r'^- '
            tag = 'ol' if ordered else 'ul'
            result.append('<'+tag+'>')
            while i < len(lines) and re.match(pattern,lines[i]):
                result.append('<li>'+inline(re.sub(pattern,'',lines[i]),source,anchors)+'</li>'); i += 1
            result.append('</'+tag+'>'); continue
        elif line.startswith('#'):
            level = len(line)-len(line.lstrip('#'))
            if level > 1:
                level = min(level+1,6)
                result.append(f'<h{level}>'+inline(line.lstrip('#').strip(),source,anchors)+f'</h{level}>')
        elif line.strip():
            result.append('<p>'+inline(line,source,anchors)+'</p>')
        i += 1
    return '\n'.join(result)

CSS = '''*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#f4f5f1;color:#1c2c3c;font-family:system-ui,'Noto Sans KR',sans-serif;line-height:1.75}main{max-width:1160px;margin:auto;padding:28px}h1{font-size:36px;line-height:1.3}h2{font-size:25px;line-height:1.4;margin-top:0}h3{font-size:19px;margin-top:26px}h4{font-size:16px}a{color:#096b70;text-underline-offset:4px}p,li,dd{overflow-wrap:anywhere}code{font-size:.92em;background:#edf2f3;padding:2px 5px;border-radius:4px;overflow-wrap:anywhere}pre{background:#142b38;color:#eff7f5;padding:18px;overflow-x:auto;border-radius:8px}pre code{background:transparent;color:inherit;padding:0;white-space:pre}.hero,article,nav{background:#fff;border:1px solid #d7e0e1;border-radius:12px;padding:28px;margin-bottom:24px}.hero{border-top:5px solid #157d7c}.eyebrow,.kind{color:#4a696c;text-transform:uppercase;letter-spacing:.08em;font-size:12px}.snapshot{font-size:12px;word-break:break-all;color:#53656b}nav ol{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 32px;padding-left:22px}nav small{display:block;font-size:11px;color:#63717a;overflow-wrap:anywhere}article{scroll-margin-top:20px}article>header{border-bottom:1px solid #dce5e5;padding-bottom:14px;margin-bottom:20px}dl{display:grid;grid-template-columns:180px minmax(0,1fr);font-size:13px;gap:5px;margin-bottom:0}dt{font-weight:600}dd{margin:0}.provenance{font-size:13px}.table-wrap{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:13px}th,td{padding:12px;text-align:left;vertical-align:top;border-bottom:1px solid #dce5e5;min-width:100px;overflow-wrap:anywhere}th{background:#edf4f3}li{margin-bottom:8px}@media(max-width:650px){main{padding:14px}.hero,article,nav{padding:18px}h1{font-size:28px}h2{font-size:23px}dl{grid-template-columns:1fr;gap:3px}dd{margin-bottom:6px}nav ol{grid-template-columns:1fr}}@media print{body{background:white}main{max-width:none}nav{display:none}article{break-before:page;border:0;padding:0}.table-wrap{overflow:visible}th,td{min-width:0}}'''

CSS += 'img{max-width:100%;height:auto}figure{margin:24px 0}figure img{display:block;border:1px solid #dce5e5;border-radius:8px}figcaption{margin-top:8px;font-size:13px;color:#53656b;overflow-wrap:anywhere}.missing-image{display:block;padding:16px;border:1px dashed #bd8132;border-radius:8px;background:#fff7e7;color:#79521d;overflow-wrap:anywhere}'

def html_document(manifest, documents):
    anchors = {row['canonical_path']:row['html_anchor'] for row in manifest['records']}
    priority = {path:n for n,path in enumerate(['AGENTS.md','README.md','memory.md','FILE_MAP.md'])}
    ordered = sorted(manifest['records'],key=lambda row:(priority.get(row['canonical_path'],4),not row['is_fact_record'],row['canonical_path']))
    nav, sections = [], []
    for row in ordered:
        path, ident = row['canonical_path'], row['html_anchor']
        nav.append('<li><a href="#'+ident+'">'+html.escape(row['title'])+'</a><small>'+html.escape(path)+'</small></li>')
        attrs = {'id':ident,'data-record-id':row['record_id'],'data-record-type':row['record_type'],
                 'data-source-path':path,'data-verification-status':row['verification_status'],
                 'data-source-ids':json.dumps(row['source_ids'],ensure_ascii=False),
                 'data-source-pages':json.dumps(row['source_pages']),
                 'data-source-sha256':row['sha256'] or 'generated-index'}
        if row.get('source_locations'):
            attrs['data-source-locations'] = json.dumps(row['source_locations'],ensure_ascii=False)
        attrs_text = ' '.join(k+'="'+html.escape(v,quote=True)+'"' for k,v in attrs.items())
        details = '<dl><dt>고유 ID</dt><dd>'+html.escape(row['record_id'])+'</dd><dt>저장소 루트 기준 경로</dt><dd><a href="../'+quote(path,safe='/')+'">'+html.escape(path)+'</a></dd><dt>자료 상태</dt><dd>'+html.escape(row['verification_status'])+'</dd></dl>'
        if row['source_ids']:
            source_links = []
            for source_id in row['source_ids']:
                location = SOURCE_BY_ID[source_id]['canonical_path']
                href = '#'+anchors[location] if location in anchors else '../'+quote(location,safe='/')
                source_links.append('<a href="'+href+'">'+html.escape(source_id)+'</a>')
            details += '<p class="provenance">출처: '+', '.join(source_links)
            if row['source_pages']:
                details += ' · portfolio-001 PDF 쪽수: '+', '.join('<a href="../sources/portfolio_bootcamp.pdf#page='+str(n)+'">'+str(n)+'</a>' for n in row['source_pages'])
            details += '</p>'
        sections.append('<article '+attrs_text+'><header><p class="kind">'+html.escape(row['record_type'])+'</p><h2>'+html.escape(row['title'])+'</h2>'+details+'</header>'+render(documents[path],path,anchors)+'</article>')
    embedded = dump(manifest).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
    return ('<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        '<meta name="archive-schema-version" content="2"><meta name="archive-path-base" content="repository_root">'
        '<meta name="archive-build-id" content="'+manifest['build_id']+'"><title>이나은 | 에이전트용 경험 원본</title><style>'+CSS+'</style></head><body><main>'
        '<section id="agent-start" class="hero"><p class="eyebrow">CAREER ARCHIVE · AGENT ENTRY</p><h1>이나은 · 경험 기록</h1>'
        '<p>에이전트 시작 위치: <a href="#guide-agents">AGENTS</a> → <a href="#guide-readme">README</a> → <a href="#guide-memory">memory</a> → <a href="#guide-file-map">파일 지도</a> → 필요한 원본 기록.</p>'
        '<p>모든 data-source-path와 파일 지도 경로는 <strong>저장소 루트 기준</strong>입니다. 아래 본문은 원본 Markdown과 같은 경험을 나타내는 생성 스냅샷입니다. 같은 고유 ID는 한 번만 집계하고 미확인 표시는 확정 사실로 바꾸지 않습니다.</p>'
        '<p>memory는 맥락이며 독립된 성과 근거가 아닙니다. HTML만 읽는 경우 이 스냅샷의 범위에서 사용하고 최신 GitHub 원본까지 확인했다고 가정하지 않습니다.</p>'
        '<p>기계용 목록은 문서 하단 <code>archive-manifest</code> JSON에도 포함됩니다. JSON을 읽지 못하더라도 파일 지도와 본문에서 같은 위치 정보를 읽을 수 있습니다.</p>'
        '<p class="snapshot">생성 입력 묶음 ID: '+manifest['build_id']+'</p></section>'
        '<nav aria-label="자료 목록"><h2>목록과 원본 위치</h2><ol>'+''.join(nav)+'</ol></nav>'
        +''.join(sections)+'<script type="application/json" id="archive-manifest">'+embedded+'</script></main></body></html>\n')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true',help='Validate without writing')
    args = parser.parse_args()
    try:
        entries = collect()
        manifest = manifest_for(entries,inputs())
        if manifest['missing_images']:
            print(f"WARNING: {len(manifest['missing_images'])} image reference(s) need attention; HTML generation will continue.",file=sys.stderr)
            for image in manifest['missing_images']:
                print('  '+image['document_path']+' -> '+image['image_path'],file=sys.stderr)
        docs = {row['canonical_path']:row['body'] for row in entries}
        docs['FILE_MAP.md'] = file_map(manifest)
        validate_links(docs)
        artifacts = {'FILE_MAP.md':docs['FILE_MAP.md'],'manifest.json':dump(manifest),
                     'docs/index.html':html_document(manifest,docs)}
        if args.check:
            stale = [p for p,text in artifacts.items() if not (ROOT/p).is_file() or read(p)!=text]
            if stale:
                print('STALE: '+', '.join(stale),file=sys.stderr); return 1
            print('PASS: IDs, source pages, links, hashes and generated files are consistent.')
        else:
            for path,text in artifacts.items():
                (ROOT/path).parent.mkdir(parents=True,exist_ok=True)
                (ROOT/path).write_text(text,encoding='utf-8')
            print('BUILT: '+', '.join(artifacts))
        print(f"Indexed {sum(row['is_fact_record'] for row in entries)} fact documents; build_id={manifest['build_id']}")
        return 0
    except (ValueError,OSError,KeyError,TypeError) as error:
        print('ERROR: '+str(error),file=sys.stderr); return 2
