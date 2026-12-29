# -*- coding: utf-8 -*-
"""november.html（凍結）を写して winter.html（冬の総まとめ）を作る。
   november.html は書きかえない。冬の版の直しはこのスクリプトに書いて作りなおす。
   使いかた: python3 tools/make_winter.py"""
import io, re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = io.open(os.path.join(ROOT, 'november.html'), encoding='utf-8').read()
o = io.open(os.path.join(ROOT, 'october.html'), encoding='utf-8').read()

def rep(a, b, count=1):
    global s
    n = s.count(a)
    assert n == count, (n, a[:60])
    s = s.replace(a, b)

def rep_block(start, end, b):
    global s
    i = s.index(start); j = s.index(end, i)
    s = s[:i] + b + s[j:]

# ---- 見出し・保存先 ----
rep('<title>オリジナル先生 — 11月マンスリー</title>', '<title>オリジナル先生 — 冬の総まとめ</title>')
rep('<div class="badge">後期 第6回 〜 第10回</div>', '<div class="badge">後期 第1回 〜 第15回</div>')
rep('<h1>11月マンスリーテスト</h1>', '<h1>冬の総まとめ</h1>')
rep("const DBN='senseiNov'", "const DBN='senseiWin'")
s = s.replace("'nov_", "'win_")
rep("app:'november'", "app:'winter'")
rep("fetch('/stories-nov.json')", "fetch('/stories-w.json')")

# ---- 作りおきの問題：3つのファイルをまとめて読む ----
rep("""    const r=await fetch('/quizbank-seed-nov.json',{cache:'no-cache'});
    if(!r.ok)return;
    const n=patchFigures(await r.json());""", """    const list=await fetchSeeds(true);
    if(!list)return;
    const n=patchFigures(list);""")
rep("""    const r=await fetch('/quizbank-seed-nov.json');
    if(!r.ok)throw new Error('HTTP '+r.status);
    const list=await r.json();""", """    const list=await fetchSeeds(false);
    if(!list)throw new Error('作りおきのファイルが読めませんでした');""")
rep("async function syncFigures(){", """/* 冬の版は、新しい5回（第11〜15回）と総復習（第1〜10回）を1つのアプリでやる。
   作りおきの問題は3つのファイルに分かれているので、まとめて読む。
   1つでも読めなかったら null（中途半端に足さない） */
const SEED_FILES=['/quizbank-seed-w.json','/quizbank-seed-nov.json','/quizbank-seed.json'];
async function fetchSeeds(noCache){
  try{
    const all=[];
    for(const f of SEED_FILES){
      const r=await fetch(f,noCache?{cache:'no-cache'}:undefined);
      if(!r.ok)return null;
      const d=await r.json(); if(Array.isArray(d))all.push(...d);
    }
    return all;
  }catch(e){ return null; }
}
async function syncFigures(){""")

# ---- 授業の日（予定表どおり。理科は水曜・社会は金曜） ----
rep_block("const ROUND_OPEN={", "function roundOpenDate", """const ROUND_OPEN={
  rika:  {11:'2026-12-02', 12:'2026-12-09', 13:'2026-12-16', 14:'2027-01-13', 15:'2027-01-20'},
  shakai:{11:'2026-12-04', 12:'2026-12-11', 13:'2026-12-18', 14:'2027-01-15', 15:'2027-01-22'}
};
""")
rep_block("const TEST_DAY=", "let plan={", """const TEST_DAY='2027-01-23';   /* 組分けテスト */
/* 12/22 復習回、12/26〜29・1/4〜7 冬期講習。授業のない冬休みを総復習にあてる */
const WEEKS=[
  {from:'2026-12-05',to:'2026-12-13',title:'第11回・第12回を1周',rounds:[11,12]},
  {from:'2026-12-14',to:'2026-12-26',title:'第12回・第13回を1周',rounds:[12,13]},
  /* 12/27 から始めて、1月末までに第1〜15回を全部1周する（親と決めた）。新しい回から先にやり、
     第14・15回は授業で習ったあと（1月末）にまわす。1日の数が理科・社会あわせて40問前後になるように区切った */
  {from:'2026-12-27',to:'2026-12-31',title:'第7・8回を1周',rounds:[7,8]},
  {from:'2027-01-01',to:'2027-01-08',title:'第9〜12回を1周',rounds:[9,10,11,12]},
  {from:'2027-01-09',to:'2027-01-14',title:'第13回と第1回を1周',rounds:[13,1]},
  {from:'2027-01-15',to:'2027-01-21',title:'第2〜4回を1周',rounds:[2,3,4]},
  {from:'2027-01-22',to:'2027-01-27',title:'第5・6回を1周',rounds:[5,6]},
  {from:'2027-01-28',to:'2027-01-31',title:'第14・15回を1周。これで全部！',rounds:[14,15]}
];
""")

# ---- 今週のめあて：算数（january.html）の行と、はじめの日のあいさつ ----
rep_block("function renderPlan(){", "/* 11月版の専用カード。", r"""/* 算数は january.html（ヤバイヤツ先生の暗算トレーニング）。jan_anzan_v1 の days[日付] に、その日にやったセットの数が入る */
const MATH_GOAL=3;
const START_DAY='2026-12-27';      /* この日から始めた。はじめて開いた日に、あいさつを出す */
const HELLO_KEY='win_hello_v1';
function mathToday(t){ try{ const d=JSON.parse(localStorage.getItem('jan_anzan_v1')||'{}'); return (d&&d.days&&d.days[t])||0; }catch(e){ return 0; } }
/* あいさつ。はじめて開いた日だけ特別なことばにして、あとは日によってかえる */
const HELLO_LINES=['そうまくん、おはよう！きょうもいっしょにやろう。','そうまくん、きょうもよろしくね。','そうまくん、来たね！きょうのぶんはこれだけ。',
  'そうまくん、まってたよ。1つずつ片づけよう。','そうまくん、きょうもコツコツいこう。','そうまくん、きょうはどこまで進めるかな。'];
function helloLine(t){
  let first=''; try{ first=localStorage.getItem(HELLO_KEY)||''; if(!first&&t>=START_DAY){ first=t; localStorage.setItem(HELLO_KEY,t); } }catch(e){ first=t; }
  if(first===t) return '👋 そうまくん、今日からよろしくね！ 冬休み、毎日いっしょにがんばろう。';
  return HELLO_LINES[Math.round(dayNum(t)/86400000)%HELLO_LINES.length];
}
/* きょうの理科・社会のぶん＝（今週ののこり＋きょうもうやった数）÷ 今週ののこり日数 */
function todayNeed(w,subj,t){
  const wk=plan.week[w.from]||{}, dy=plan.day[t]||{};
  const pool=weekPool(w,subj), done=pool.filter(q=>wk[qKey(q)]).length, today=dy[subj]||0;
  const daysLeft=Math.round((dayNum(w.to)-dayNum(t))/86400000)+1;
  const goal=Math.ceil((pool.length-done+today)/daysLeft);
  return {pool,done,all:pool.length,today,goal,rest:Math.max(0,goal-today)};
}
/* 「きょうやること」の はじめる：今週の回の、今週まだ答えていない問題から（20問ずつ） */
function startToday(subj){
  const w=curWeek(); if(!w)return;
  const t=ymd(Date.now()), n=todayNeed(w,subj,t), wk=plan.week[w.from]||{};
  if(!n.all){toast('まだ問題がないよ');return;}
  const left=n.pool.filter(q=>!wk[qKey(q)]);
  const run=()=>{ qList=pickFresh(left.length?left:n.pool,Math.min(20,Math.max(n.rest,1))); beginQuiz(subj,'free',SUBJ[subj].n+' きょうのぶん'); };
  /* 社会は読み物を先に読む（れんしゅうと同じ）。今週の回のうち、のこりがいちばん多い回の話 */
  let r=0,mx=-1; w.rounds.forEach(x=>{const c=left.filter(q=>q.round===x).length; if(c>mx){mx=c;r=x;}});
  const st=introStory(subj,r);
  if(st){ showIntroStory(st,run); return; }
  run();
}
function todoRow(no,done,label,sub,btn){
  return '<div class="todo'+(done?' ok':'')+'"><span class="tn">'+(done?'✅':no)+'</span><span class="tl">'+label+(sub?'<small>'+sub+'</small>':'')+'</span>'+(done?'':btn)+'</div>';
}
function renderPlan(){
  const el=document.getElementById('plan'); if(!el)return;
  const t=ymd(Date.now()), w=curWeek();
  /* 組分けテストは国語と算数だけなので、理科・社会のこのアプリではテストの日を出さない（親の指摘） */
  if(!w){
    el.style.display=t>WEEKS[WEEKS.length-1].to?'block':'none';
    el.innerHTML='<div class="pt">🎉 冬の総まとめ、おつかれさま！</div>';
    return;
  }
  const NO='①②③④⑤';
  let k=0, all=0, ok=0, h='';
  const row=(done,label,sub,btn)=>{ all++; if(done)ok++; return todoRow(NO[k++],done,label,sub,btn); };
  ['rika','shakai'].forEach(s=>{
    const n=todayNeed(w,s,t);
    if(!n.all) return;
    const fin=n.done>=n.all||n.rest===0;
    h+=row(fin,SUBJ[s].n+'　れんしゅう '+n.goal+'問',
      n.done>=n.all?'今週のぶんは1周できた！':(n.today?'きょう '+n.today+'問やった・':'')+w.title.replace(/^冬休み：/,''),
      '<button class="btn sm" onclick="startToday(\''+s+'\')">はじめる'+(n.rest>20?'（20問）':'')+'</button>');
  });
  const due={}; ['rika','shakai'].forEach(s=>{due[s]=reviewOf(s).filter(isDue).length;});
  if(due.rika||due.shakai)
    h+=row(false,'まちがい直し',['rika','shakai'].filter(s=>due[s]).map(s=>SUBJ[s].n+' '+due[s]+'問').join('・'),
      ['rika','shakai'].filter(s=>due[s]).map(s=>'<button class="btn sm warn" onclick="startReview(\''+s+'\')">'+SUBJ[s].n+'</button>').join(''));
  const m=mathToday(t);
  h+=row(m>=MATH_GOAL,'算数　暗算 '+MATH_GOAL+'セット',m?'きょう '+m+'セットやった':'ヤバイヤツ先生の鬼コーチ（1セット20問）',
    '<a class="btn sm" href="/january.html">ひらく</a>');
  const md=(+t.slice(5,7))+'/'+(+t.slice(8)), wd='日月火水木金土'[new Date(Date.now()).getDay()];
  el.style.display='block';
  el.innerHTML='<div class="hello">'+helloLine(t)+'</div>'
    +'<div class="ph"><span class="pt">📋 きょうやること<small>'+md+'（'+wd+'）</small></span><span class="pd">'+ok+'／'+all+'</span></div>'
    +h
    +(ok===all?'<div class="alldone">🎉 きょうのぶんは全部おわり！ 50問チャレンジで腕だめししてもいいよ</div>':'')
    +'<div class="pg" style="margin-top:12px">今週のめあて（'+(+w.from.slice(5,7))+'/'+(+w.from.slice(8))+'〜'+(+w.to.slice(5,7))+'/'+(+w.to.slice(8))+'）：'+w.title+(w.note?'　'+w.note:'')+'</div>';
}
window.addEventListener('pageshow',e=>{ if(e.persisted) renderPlan(); });
""")
rep(".plan .today{", ".plan .hello{background:linear-gradient(135deg,#ffe9a8,#ffd27a);color:#3a2600;border-radius:12px;padding:10px 14px;margin-bottom:10px;font-weight:900;font-size:1.05rem;line-height:1.6}\n.plan .hello small{font-weight:600;font-size:.82rem}\n.plan .mgo{color:#e8c46a;text-decoration:none}\n.plan .todo{display:flex;align-items:center;gap:12px;padding:10px 12px;margin:8px 0;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);border-radius:12px}\n.plan .todo.ok{opacity:.6}\n.plan .todo .tn{font-size:1.3rem;font-weight:900;color:var(--gold);min-width:1.6em;text-align:center}\n.plan .todo .tl{flex:1;font-weight:800;font-size:1.02rem;line-height:1.4}\n.plan .todo .tl small{display:block;font-weight:500;font-size:.78rem;color:var(--muted)}\n.plan .todo .btn.sm{padding:9px 16px;font-size:.92rem;margin-left:6px;text-decoration:none;display:inline-block;color:inherit}\n.plan .alldone{margin-top:10px;font-weight:900;color:#5fe0a0}\n.plan .today{")

# ---- 50問チャレンジのカード（絵が届いたら Cards.json に sp10〜sp12 を足す） ----
rep("const CHALLENGE_CARD={rika:'sp07', shakai:'sp08'};", "const CHALLENGE_CARD={rika:'sp10', shakai:'sp11'};")
rep("const FUSION_CARD='sp09';", "const FUSION_CARD='sp12';")

# ---- 白地図：問題の回ごとに、その地方だけを大きく出す ----
rep_block("const MAP_PREFS=[", "let mapPick=null;", """/* 冬の版は第1〜15回をぜんぶ出すので、問題の回によって地図の範囲を切りかえる。
   日本全体だと大阪府や奈良県が小さすぎて見分けられないため */
const MAP_REGIONS={
  kinki:[20,21,23,24,25,26,27,28,29,30],          /* 第1〜5回：近畿・中部の10府県 */
  kanto:[8,9,10,11,12,13,14,17,18,19,22],          /* 第6〜10回：関東7都県・石川・福井・山梨・静岡 */
  tohoku:[2,3,4,5,6,7,15,16],                     /* 第11〜14回：東北6県・新潟・富山 */
  /* この地図の北海道は左にずらした差しこみなので、入れると横に広がって小さくなる。
     第15回（北海道）の問題のときだけ入れる */
  hokkaido:[1,2,3,4,5,6,7,15,16]
};
function regionOf(q){ const r=(q&&q.round)||0; return r<=5?'kinki':r<=10?'kanto':r<=14?'tohoku':'hokkaido'; }
let MAP_REGION='kanto', MAP_PREFS=MAP_REGIONS.kanto;
const MAP_VIEWS={};
/* その地方の外わくを、地図の座標で測って決める（画面の大きさや縦横比によらない）。
   地方ごとに1回測ったらおぼえておく。地図が見えているときに呼ぶこと */
function mapView(svg){
  if(MAP_VIEWS[MAP_REGION])return MAP_VIEWS[MAP_REGION];
  svg.setAttribute('viewBox','0 0 1000 1000');
  const inv=svg.getScreenCTM()&&svg.getScreenCTM().inverse();
  if(!inv)return '0 0 1000 1000';
  let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
  MAP_PREFS.forEach(c=>{
    /* 東京都は伊豆諸島・小笠原諸島まで入っているので、外わくに入れると地図が
       はるか南までのびて小さくなる。本土は埼玉・神奈川・千葉の外わくに入る */
    if(c===13)return;
    const g=svg.querySelector('.prefecture[data-code="'+c+'"]'); if(!g)return;
    const r=g.getBoundingClientRect();
    [[r.left,r.top],[r.right,r.bottom]].forEach(([x,y])=>{
      const pt=svg.createSVGPoint(); pt.x=x; pt.y=y; const u=pt.matrixTransform(inv);
      x0=Math.min(x0,u.x); y0=Math.min(y0,u.y); x1=Math.max(x1,u.x); y1=Math.max(y1,u.y);
    });
  });
  if(!(x1>x0))return '0 0 1000 1000';
  const px=(x1-x0)*.08, py=(y1-y0)*.06;
  MAP_VIEWS[MAP_REGION]=[x0-px,y0-py,x1-x0+2*px,y1-y0+2*py].map(v=>Math.round(v)).join(' ');
  return MAP_VIEWS[MAP_REGION];
}
""")
rep("""function setupMapPick(q){
  const svg=document.getElementById('japan-svg-map');""", """function setupMapPick(q){
  const svg=document.getElementById('japan-svg-map');
  MAP_REGION=regionOf(q); MAP_PREFS=MAP_REGIONS[MAP_REGION];""")
rep("""  /* 10月版にあった琵琶湖（滋賀県の穴）の救済は、範囲外になったので外した */
  svg.onclick=null;""", """  /* 琵琶湖は滋賀県の形にあいた「穴」なので、湖をタップしてもどの県にも当たらない。
     滋賀県のわくの中でどの県にも当たらなかったタップは滋賀県としてあつかう（10月版と同じ） */
  svg.onclick=(mapPick&&MAP_REGION==='kinki')?function(ev){
    if(ev.target.closest&&ev.target.closest('.prefecture'))return;
    const sg=svg.querySelector('.prefecture[data-code="25"]'); if(!sg)return;
    const r=sg.getBoundingClientRect();
    if(ev.clientX>=r.left&&ev.clientX<=r.right&&ev.clientY>=r.top&&ev.clientY<=r.bottom)pickPref(sg);
  }:null;""")
rep("if(!MAP_VIEW) requestAnimationFrame", "if(!MAP_VIEWS[MAP_REGION]) requestAnimationFrame")

# ---- 地図をタップする問題：10月版・11月版の問題に、第11〜15回を足す ----
oct_rows = re.search(r"const MAP_PICK=\[\n(.*?)\n\];", o, re.S).group(1)
nov_rows = re.search(r"const MAP_PICK=\[\n(.*?)\n\];", s, re.S).group(1)
NEW = [
 ("新潟県",11,"県庁所在地の新潟市"),("新潟県",11,"日本有数の米どころ、越後平野"),("新潟県",11,"トキを保護する施設がある佐渡島"),
 ("新潟県",11,"金属洋食器づくりの燕市"),("新潟県",11,"麻の織物、小千谷ちぢみ"),("新潟県",11,"世界ジオパークの糸魚川"),
 ("富山県",11,"県庁所在地の富山市"),("富山県",11,"日本最大級のアーチ式ダム、黒部ダム"),("富山県",11,"五箇山の合掌造り集落"),
 ("富山県",11,"「越中富山の薬売り」"),("富山県",11,"氷見の寒ぶり"),("富山県",11,"チューリップの砺波平野"),
 ("山形県",12,"県庁所在地の山形市"),("山形県",12,"日本三大急流の最上川"),("山形県",12,"山寺ともよばれる立石寺"),
 ("山形県",12,"将棋のこまの天童市"),("山形県",12,"さくらんぼ（佐藤錦）"),("山形県",12,"米どころの庄内平野"),
 ("福島県",12,"県庁所在地の福島市"),("福島県",12,"磐梯山の噴火でできた猪苗代湖"),("福島県",12,"「会津富士」の磐梯山"),
 ("福島県",12,"牛の形の人形、赤べこ"),("福島県",12,"会津若松の鶴ヶ城"),("福島県",12,"ももの福島盆地"),
 ("宮城県",13,"県庁所在地の仙台市"),("宮城県",13,"日本三景の松島"),("宮城県",13,"仙台七夕まつり"),
 ("宮城県",13,"お米づくりの仙台平野"),("宮城県",13,"仙台城（青葉城）"),("宮城県",13,"笹かまぼこと牛タン"),
 ("岩手県",13,"県庁所在地の盛岡市"),("岩手県",13,"平泉の中尊寺金色堂"),("岩手県",13,"鉄びんの南部鉄器"),
 ("岩手県",13,"日本で初めての地熱発電、松川"),("岩手県",13,"かっぱの言い伝えの遠野市"),("岩手県",13,"わんこそば"),
 ("秋田県",14,"県庁所在地の秋田市"),("秋田県",14,"秋田竿燈まつり"),("秋田県",14,"干拓された八郎潟"),
 ("秋田県",14,"日本で最も深い田沢湖"),("秋田県",14,"なまはげの男鹿半島"),("秋田県",14,"きりたんぽ"),
 ("青森県",14,"県庁所在地の青森市"),("青森県",14,"りんごの津軽平野"),("青森県",14,"ねぶた祭"),
 ("青森県",14,"縄文時代の三内丸山遺跡"),("青森県",14,"大間のまぐろ"),("青森県",14,"桜の名所の弘前城"),

]
new_rows = ",\n".join('  ["%s",%d,"%s"]' % r for r in NEW)
s = s.replace("const MAP_PICK=[\n" + nov_rows + "\n];",
              "const MAP_PICK=[\n" + oct_rows + ",\n" + nov_rows + ",\n" + new_rows + "\n];")
rep("q:r[2]+'があるのは、どの都県？'", "q:r[2]+'があるのは、どの都道府県？'")

# 地図の data-code は北海道〜栃木だけ "01"〜"09" と0がついていて、"1"〜"9" で探すと見つからなかった
# （11月版では茨城県・栃木県が光らなかった）。0を取ってそろえる
s = re.sub(r'data-code="0(\d)"', r'data-code="\1"', s)

# ---- 読み物：社会の都道府県の話だけを、その回のれんしゅうの前に1回読ませる ----
# 11月版では、20問ごとに開くごほうびの読み物はほとんど読まれなかった（親の話）。
# 冬の版は、ホームの「学園 夜話」のボタンと20問ごとの解放をやめ、
# 社会のれんしゅうを始めるときに、その回の県の話（まだ読んでいないもの）を先に出す
rep("""      <button class="nav" onclick="go('s-stories')">
        <span class="ic">📖</span>
        <span class="tx"><b>学園 夜話</b><small id="nav-stories">よみこみ中…</small></span>
      </button>
""", "")
rep("  document.getElementById('nav-stories').textContent=", "  if(document.getElementById('nav-stories'))document.getElementById('nav-stories').textContent=")
rep("""    if(practiceCount%STORY_EVERY===0){
      const story=unlockNext();""", """    if(false){   /* 冬の版は20問ごとの解放をしない（社会の話は、れんしゅうの前に読む） */
      const story=unlockNext();""")
rep("""function startFlash(subj){
  const r=roundOf(subj);
  const pool=poolOf(subj,r);
  if(pool.length<1){toast('まだ問題がないよ。「問題をつくる」から入れてね','var(--warn)');return;}""", """/* 社会のれんしゅうの前に読む話。えらんだ回の、まだ読んでいない県の話を1つ。
   「ぜんぶ」のときは、習った回のうち いちばん新しい回の話から。読んだ話の id は win_stories_v1 に入る */
function introStory(subj,r){
  if(subj!=='shakai')return null;
  const c=STORIES.filter(s=>s.subj==='shakai'&&storyOpen(s)&&unlocked.indexOf(s.id)<0&&(!r||s.round===r));
  c.sort((a,b)=>r?a.no-b.no:(b.round-a.round)||(a.no-b.no));
  return c[0]||null;
}
function introShowAns(b){ b.style.display='none'; b.nextElementSibling.style.display=''; }
function showIntroStory(s,then){
  const ov=document.createElement('div');
  ov.className='ov';
  ov.style.alignItems='flex-start'; ov.style.overflowY='auto';
  ov.innerHTML='<div class="getbox" style="max-width:760px;width:100%;text-align:left;margin:24px auto">'
    +'<div style="color:var(--gold);font-weight:900;font-size:.8rem;letter-spacing:.12em">📖 先に読もう　'+esc(s.pref||'')+'</div>'
    +'<h2 style="margin:6px 0 14px">'+esc(s.title)+'</h2>'
    +s.body.map(p=>'<p style="line-height:2.05;margin:0 0 10px;font-size:1.05rem">'+esc(p)+'</p>').join('')
    +((s.quiz&&s.quiz.length)?'<div class="squiz"><div class="h">よんだら こたえよう</div>'
      +s.quiz.map((z,i)=>'<div class="sq"><div class="qq">Q'+(i+1)+'　'+esc(z.q)+'</div>'
        +'<button class="btn ghost" onclick="introShowAns(this)">答えを見る</button>'
        +'<div class="aa" style="display:none"><b>'+esc(z.a)+'</b>'+(z.explain?'<span>'+esc(z.explain)+'</span>':'')+'</div></div>').join('')
      +'</div>':'')
    +'<button class="btn gold" style="width:100%;margin-top:14px">問題をはじめる</button></div>';
  document.body.appendChild(ov);
  ov.querySelector('.btn.gold').onclick=()=>{ ov.remove(); unlocked.push(s.id); saveUnlocked(); then(); };
}
function startFlash(subj){
  const r=roundOf(subj);
  const pool=poolOf(subj,r);
  if(pool.length<1){toast('まだ問題がないよ。「問題をつくる」から入れてね','var(--warn)');return;}
  const st=introStory(subj,r);
  if(st){ showIntroStory(st,()=>startFlashNow(subj)); return; }
  startFlashNow(subj);
}
function startFlashNow(subj){
  const r=roundOf(subj);
  const pool=poolOf(subj,r);""")


# ── UR・UR+（ブックシップのカード）の段。11月版は凍結なので、冬の版でだけ足す ──
rep("const RNAME=['','N','SR','SSR','R','伝説','神覚者','四天王','無限','禁呪'];",
    "const RNAME=['','N','SR','SSR','R','伝説','神覚者','四天王','無限','禁呪','UR','UR+'];")
rep("const RCOL=['','#aaa','#44ccff','#ff8800','#dd44ff','#ff2288','#ffd700','#66ffee','#ffffff','#7cff3a'];",
    "const RCOL=['','#aaa','#44ccff','#ff8800','#dd44ff','#ff2288','#ffd700','#66ffee','#ffffff','#7cff3a','#ff5544','#ff9a3c'];\n"
    "/* 並べる順（上から）。数字の大きさ＝レアではない。UR(10)・UR+(11) は伝説の上・神覚者の下 */\n"
    "const RORDER=[9,8,7,6,11,10,5,4,3,2,1];\n"
    "function rstar(r){ return r>=10?'👑':new Array((r||1)+1).join('★'); }")
rep("new Array((card.rarity||1)+1).join('★')+' '+RNAME[card.rarity]", "rstar(card.rarity)+' '+RNAME[card.rarity]")
rep("""  for(let r=9;r>=1;r--){
    const list=CARDS.filter(c=>c.rarity===r);""", """  for(const r of RORDER){
    const list=CARDS.filter(c=>c.rarity===r);""")
rep("+new Array(r+1).join('★')+' '+RNAME[r]+'</b>'", "+rstar(r)+' '+RNAME[r]+'</b>'")
# 出る確率: N50 / SR23 / SSR15 / R8 / UR1.5 / UR+0.5 / 伝説2（URの2%はNから回した）
rep("let want; if(r<52)want=1; else if(r<75)want=2; else if(r<90)want=3; else if(r<98)want=4; else want=5;",
    "let want; if(r<50)want=1; else if(r<73)want=2; else if(r<88)want=3; else if(r<96)want=4; else if(r<97.5)want=10; else if(r<98)want=11; else want=5;")
rep("レアリティの配分（N52/SR23/SSR15/R8/伝説2）は drawOne のまま。", "レアリティの配分（N50/SR23/SSR15/R8/UR1.5/UR+0.5/伝説2）は drawOne のまま。")


# ── れんしゅうの回のチップ（親の提案）──
# ・第1〜10回は総復習なので、ふだんはしまっておき「▸ 第1〜10回」で開く
# ・「第◯回」だと中身がわからないので、チップには単元の名前を出す（ROUND_NAME）
rep("""function poolOf(subj,round){""", """/* 単元の名前。社会は回の都道府県、理科は回の中身から付けた */
const ROUND_NAME={
  rika:{1:'川・湖と魚',2:'雲と天気',3:'もののとけ方',4:'ものの燃え方',5:'ほ乳類',6:'鳥',7:'動物のなかま分け',
        8:'骨と内臓',9:'光',10:'音',11:'磁石',12:'電気と電球',13:'星と星座',14:'月',15:'太陽と惑星'},
  shakai:{1:'京都・奈良',2:'大阪・和歌山',3:'兵庫・滋賀',4:'愛知・三重',5:'長野・岐阜',6:'静岡・山梨・埼玉',
        7:'東京・神奈川',8:'茨城・千葉',9:'栃木・群馬',10:'石川・福井',11:'新潟・富山',12:'山形・福島',
        13:'宮城・岩手',14:'青森・秋田',15:'北海道'}
};
function rname(s,r){ return (ROUND_NAME[s]||{})[r]||('第'+r+'回'); }
function rlabel(s,r){ return '第'+r+'回 '+rname(s,r); }
/* null のあいだは、えらんでいる回が第1〜10回のどれかなら開いておく */
const roundsOpen={rika:null, shakai:null};
function roundsAreOpen(s){ const c=roundOf(s); return roundsOpen[s]===null?(c>0&&c<=10):roundsOpen[s]; }
function toggleRounds(s){ roundsOpen[s]=!roundsAreOpen(s); renderHome(); }
function poolOf(subj,round){""")
rep("""    const chips=rs.length>1
      ? '<div class="rounds">'+chip(0,'ぜんぶ')+rs.map(r=>chip(r,'第'+r+'回')).join('')+'</div>'
      : '';""", """    const olds=rs.filter(r=>r<=10), news=rs.filter(r=>r>10);
    const open=roundsAreOpen(s);
    const chips=rs.length>1
      ? '<div class="rounds">'+chip(0,'ぜんぶ')
        +news.map(r=>chip(r,rname(s,r))).join('')
        +(olds.length>1?'<button class="rchip" onclick="toggleRounds(\\''+s+'\\')">'+(open?'▾ とじる':'▸ 第1〜10回')+'</button>':'')
        +'</div>'
        +(open&&olds.length>1?'<div class="rounds" style="margin-top:6px">'+olds.map(r=>chip(r,rname(s,r))).join('')+'</div>':'')
      : '';""")
rep("+(cur?'　第'+cur+'回':'')+'</button>'", "+(cur?'<small>'+rlabel(s,cur)+'</small>':'')+'</button>'")
rep("SUBJ[subj].n+' れんしゅう'+(r?'　第'+r+'回':'')", "SUBJ[subj].n+' れんしゅう'+(r?'　'+rlabel(subj,r):'')")

# ---- 算数（ヤバイヤツ先生の暗算トレーニング。前は者郎方無の事件ファイル）の入口を、理科・社会の下に置く（ホームからは外した。親の指摘）
rep('<div class="subjrow" id="subjrow"></div>', """<div class="subjrow" id="subjrow"></div>
    <a class="mathcard" href="/january.html">
      <img src="/img/teachers/yabaiyatsu.webp" alt="" onerror="this.outerHTML='<span class=&quot;mi&quot;>💪</span>'">
      <span class="mt"><small>算数</small><b>ヤバイヤツ先生の暗算トレーニング</b><span>1セット20問。紙を使わず、速く正確に</span></span>
      <span class="mg">ひらく →</span>
    </a>""")
rep(".subjrow{display:grid;", """.mathcard{display:flex;align-items:center;gap:16px;background:var(--panel);border:1px solid rgba(232,196,106,.45);border-radius:18px;padding:14px 18px;margin:0 0 16px;color:inherit;text-decoration:none}
.mathcard img,.mathcard .mi{width:64px;height:64px;border-radius:50%;object-fit:cover;object-position:top;flex-shrink:0;font-size:2.2rem;display:flex;align-items:center;justify-content:center;background:rgba(232,196,106,.12)}
.mathcard .mt{flex:1;display:flex;flex-direction:column;gap:2px}
.mathcard .mt small{color:#e8c46a;font-weight:900;font-size:.78rem;letter-spacing:.1em}
.mathcard .mt b{font-size:1.15rem}
.mathcard .mt span{color:var(--muted);font-size:.85rem}
.mathcard .mg{color:#e8c46a;font-weight:900;white-space:nowrap}
.subjrow{display:grid;""")

out = os.path.join(ROOT, 'winter.html')
io.open(out, 'w', encoding='utf-8').write(s)
print('wrote', out, len(s))
