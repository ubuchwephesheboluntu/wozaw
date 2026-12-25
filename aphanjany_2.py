import random
import time
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Umdlalo Wamagama esiZulu", page_icon="🔎", layout="centered")

# Amagama ayimfihlo athathwe ohlwini olunikeziwe.
AMAGAMA = [
    "dinsi", "ubude", "ala", "bhuqe", "inja", "vuka", "azi", "ubaba", "bala", "beka",
    "cela", "uju", "dala", "dela", "duma", "fana", "fika", "gula", "hamba", "hlela",
    "lala", "ucu", "lima", "loba", "lula", "eluka", "qhina", "misa", "inono", "neka",
    "unina", "noma", "nuka", "phaka", "phela", "phika", "qala", "qeda", "qina", "sala",
    "suza", "siza", "suka", "shipha", "vela", "vula", "wena", "yena", "woza", "zala",
    "amanzi", "amanga", "amandla", "amasimu", "amashumi", "isandla", "isango", "isikole",
    "isinkwa", "isitulo", "ithanga", "izandla", "izinkomo", "umfundi", "ubisi", "uboya",
    "ukudla", "ukufa", "ukufika", "ukulala", "ukuma", "ukubona", "ukubhala", "ukuhamba",
    "ukufunda", "ukusebenza", "inxele", "umfana", "umfula", "umgodi", "umhlaba", "umoya",
    "umuntu", "umuthi", "umuzi", "uzalo", "inyoni", "imali", "indoda", "ingane", "indlu",
    "izulu", "ilanga", "inyanga", "izinkuni", "umngane", "umndeni", "umsebenzi", "ukudlala",
    "ukucula", "ukusiza", "ukubuza", "ukuphila", "uthando", "iqabunga", "ukuphuza", "ukuthenga",
    "ukuthengisa", "ubuchopho", "ukuvuka", "umkhuhlane", "ukugeza", "ukupheka", "ukushanela",
    "ukubala", "ukufundisa", "ukukhuluma", "ukulalela", "ukucabanga", "ilifu", "ukukhohlwa",
    "emmome", "ukuvala", "ukubamba", "ukulahla", "umhlahlandlela", "ukufuna", "ukuthanda",
    "ukwesaba", "ukujabula", "ukukhala", "mamatheka", "ukugijima", "ukuhleka", "amathe",
    "ukudansa", "ukudweba", "immbila", "abafundi", "uluntu", "abazali", "isizwe", "izibazi",
    "amakhaya", "amakhanda", "amakhasi", "amakhono", "intuthwane", "amapensela", "amafasitela",
    "amapulazi", "amabhodlela", "isibhakabhaka", "abantwana", "izikole", "izincwadi", "izihlalo",
    "izicathulo", "izimbali", "izinkanyezi", "izintaba", "izihlahla", "izilwane", "izinyawo",
    "izinkinga", "izimpendulo", "izifundo", "izindaba", "izithombe", "emkhathini", "izindlela",
    "izethulo", "izithelo", "isibindi", "izinsuku", "izinyanga", "izimpahla", "izibuko", "isigidi",
    "ikhulu", "inkulungwane", "shumayela", "shayela", "umshayeli", "umculi", "umlimi", "umakhi",
    "umthengisi", "umakhelwane", "umzali", "umntwana", "umkhumbi", "umgwaqo", "shanyela", "umdlalo",
    "umculo", "umlando", "cabanga", "umthetho", "umhlangano", "umkhosi", "gcagcelwa", "umzimba",
    "umlenze", "umunwe", "umkhono", "umhlane", "ikhanda", "ikhaya", "bhodla", "ihhashi", "ihubo",
    "inqola", "ihhovisi", "emlilweni", "isikhathi", "yenda", "isithelo", "isihluthulelo", "isibonelo",
    "isigubhu", "isivumelwano", "isiketi", "isikhwama", "isibhedlela", "ukwetshisa", "isitimela",
    "izikhukhula", "isikhova", "isiphuzo", "isidlo", "isixazululo", "ukuphumelela", "ukubambisana",
    "ukuzimisela", "ukuzivocavoca", "ukuxoxisana", "uzamcolo", "ukulungisa", "ukuhlela", "inkululeko",
    "umthandazo", "ukuthuthuka", "ukuziphatha", "ukuzilolonga", "ukuzibophezela", "bingelela", "ukubonga",
    "ukuxolisa", "ukuphendula", "ukuchaza", "ukubonisa", "ukuhlola", "fundisa", "cwayiza", "ukwakha",
    "umkhondo", "ukuguqula", "ukuhlanganisa", "ukuhlukanisa", "ukulinganisa", "imikhonto", "ukubhukuda",
    "ukukhwela", "ukushayela", "ukuthunga", "amadolo", "ubungane", "ubumnandi", "hlakanipha", "ubuhle",
    "ububele", "ubuqotho", "ubuthongo", "ubuhlungu", "ubungcweti", "ubulungiswa", "inhliziyo", "ubumnene",
    "ubumqoka", "ubunzima", "ubukhulu", "ubuningi", "umkhomazi", "ububanzi", "ubunono", "umlotha",
    "ukuzithoba", "imisebe", "ukuzimela", "emathunjini", "ukubekezela", "umgede", "isiziba", "juluka",
    "ukuzilungiselela", "inhlabathi", "ukuziphendulela", "ukuhlakanipha", "ukukhuthazeka", "thumba",
    "ntshontshwa", "umkhulungwane", "ukuxhumana", "ukuxazulula", "ukuhlalisana", "ukuhlukumezeka",
    "ezombusazwe", "ukucabangisisa", "ukuzindla", "ezokuthutha", "umengameli", "umshumayeli", "ukuhleleka",
    "ukulungiselela", "minya", "minza", "ukubabuthakathaka", "isehlukaniso", "indandatho", "isicoco",
    "indondo", "isihluthu", "intshebe", "phaphatha", "ukuthakazelelana", "qhwanda", "ukwazisana",
    "izingqungqulu", "impatha", "iziko", "ukuthandana", "ukuthandeka", "ukuthandazela", "intombazane",
    "kitazeka", "imizwilili", "igidangoma", "isifundiswa", "xilongeka", "izipopolo", "ezimbonini",
    "izithandani", "ukwenziwa", "umabhalane", "incwadi", "ichweba", "emhosheni", "ukuhlwa", "ikwindla",
    "ihlobo", "imvuselelo", "intwasahlobo", "emndenini", "ukusizana", "umkhomo", "ukubuyisana", "ukubuyekeza",
    "isikhungo", "ukuphakamisana", "umkhakha", "ukwehlukanisa", "ukwehluleka", "ukuphazamiseka",
    "ukuphazamisana", "isikhukhukazi", "ukufuya", "ukuzikhumbuza", "ukuzifundisa", "izinwele", "ukuzilawula",
    "ilala", "inkonkoni", "ubucwebe", "ukuzibandakanya", "intshontsho", "izihlabathi", "emsamo", "izitshalo",
    "ubhontshisi", "lulama", "ubhejane", "uchungechunge", "uxhaxha", "utshwala", "ukuthwala", "indlondlo",
    "isiqhwaga", "isibhakela", "itshitshi", "indlulamithi", "amanxusa", "umdlavuza", "umthombo", "isiphongo",
    "ihwanqa", "izelamani", "impumalanga", "cathula", "amalahle", "ndindizela", "didizela",
]

st.markdown("""<style>
[data-testid="stAppViewContainer"] {background:linear-gradient(135deg,#fff9e8,#effaf5);}
.help{text-align:center;color:#375e4f;font-size:.95rem;}
</style>""", unsafe_allow_html=True)
st.title("🔬 Uhlelo Lomdlalo Wezinhlamvu Zamagama esiZulu")
st.markdown("### Uhlelo Lokufunda Ngokwakheka Kwamagama esiZulu")
st.markdown("---")
st.markdown("<p class='help'>Hudula igundane noma umunwe phezu kwezinhlamvu. Igama lingavela kunanoma yiluphi uhlangothi - oluqondile noma olutshekile.</p>", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### 👥 Umsunguli wohlelo")
    st.info("**Lolu hlelo lusungulwe ngu:**\n\n🎓 **Mthuli Buthelezi**\n\n🎓 **Isikhungo Sezobuchwepheshe Boluntu™**\n\n**ubuchwephesheboluntu@gmail.com**")
    st.markdown("---")
    st.markdown("### 📘 Indlela yokudlala")
    st.write("Hudula igundane noma umunwe wakho phezu kwezinhlamvu zamagama.")

# Umdlalo ugijima ngaphakathi kwengxenye ezimele ye-HTML; awudingi ifolda yengxenye yangaphandle.
import json
WORDS_JSON = json.dumps(list(dict.fromkeys(AMAGAMA)), ensure_ascii=False)
GAME_HTML = r'''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>
*{box-sizing:border-box}body{margin:0;padding:10px;background:transparent;font-family:system-ui,Arial;color:#173b32}.top{display:flex;justify-content:space-between;gap:12px;align-items:center;max-width:580px;margin:0 auto 8px;font-weight:800;font-size:18px}.board{display:grid;gap:5px;width:min(96vw,560px);margin:10px auto;touch-action:none;user-select:none}.cell{aspect-ratio:1;display:flex;align-items:center;justify-content:center;border-radius:10px;background:white;color:#173b32;font-weight:800;font-size:clamp(14px,4vw,22px);box-shadow:0 2px 6px #174c3220;border:2px solid #dcebe4;touch-action:none}.cell.hit{background:#f7c948;border-color:#e5a900}.hint{text-align:center;color:#375e4f}.modal{display:none;position:fixed;inset:0;background:#173b3288;align-items:center;justify-content:center;z-index:5}.box{background:white;border-radius:18px;padding:24px;text-align:center;max-width:90vw;box-shadow:0 10px 40px #0004}.box h2{margin-top:0}.box button{background:#24734f;color:#fff;border:0;border-radius:10px;padding:12px 22px;font-size:17px;font-weight:700}.float{position:fixed;font-size:28px;animation:up 2.5s ease-out forwards;pointer-events:none;z-index:9}@keyframes up{to{transform:translateY(-95vh) rotate(360deg);opacity:0}}
</style></head><body><div class="top"><span id="clock">⏳ 60 s</span><span id="score">Amaphuzu: 0</span></div><div class="hint">Khetha igama elifihliwe ngokudonsa phezu kwezinhlamvu.</div><div id="board" class="board"></div><div id="modal" class="modal"><div class="box"><h2 id="message"></h2><p id="extra"></p><button id="next">Dlala futhi</button></div></div><script>
const WORDS=__WORDS__,ABC='abcdefghijklmnoprstuvwxyz',board=document.getElementById('board');let word='',grid=[],n=9,seen=[],active=false,score=0,level=3,seconds=60,won=false;
function choose(){let same=WORDS.filter(w=>w.length===level),longer=WORDS.filter(w=>w.length>level);return (same.length?same:(longer.length?longer:WORDS))[Math.floor(Math.random()*(same.length?same.length:(longer.length?longer:WORDS).length))]}
function round(reset=false){won=false;document.getElementById('modal').style.display='none';word=choose();n=Math.min(15,Math.max(9,word.length+2));grid=Array.from({length:n},()=>Array.from({length:n},()=>ABC[Math.floor(Math.random()*ABC.length)]));let dirs=[[0,1],[0,-1],[1,0],[-1,0],[1,1],[1,-1],[-1,1],[-1,-1]],spots=[];for(let [dr,dc] of dirs)for(let r=0;r<n;r++)for(let c=0;c<n;c++)if(r+dr*(word.length-1)>=0&&r+dr*(word.length-1)<n&&c+dc*(word.length-1)>=0&&c+dc*(word.length-1)<n)spots.push([r,c,dr,dc]);let [r,c,dr,dc]=spots[Math.floor(Math.random()*spots.length)];[...word].forEach((ch,i)=>grid[r+dr*i][c+dc*i]=ch);draw();if(reset)seconds=60;tick()}
function draw(){board.innerHTML='';board.style.gridTemplateColumns=`repeat(${n},1fr)`;grid.flat().forEach((ch,i)=>{let d=document.createElement('div');d.className='cell';d.dataset.i=i;d.textContent=ch.toUpperCase();board.appendChild(d)})}
function mark(el){if(!el||el.dataset.i===undefined)return;let idx=+el.dataset.i;if(seen.includes(idx))return;if(seen.length){let prev=seen[seen.length-1],a=[Math.floor(prev/n),prev%n],b=[Math.floor(idx/n),idx%n],steps=Math.max(Math.abs(b[0]-a[0]),Math.abs(b[1]-a[1]));for(let k=1;k<steps;k++){let rr=Math.round(a[0]+(b[0]-a[0])*k/steps),cc=Math.round(a[1]+(b[1]-a[1])*k/steps),mid=rr*n+cc;if(!seen.includes(mid)){seen.push(mid);board.children[mid].classList.add('hit')}}}seen.push(idx);el.classList.add('hit')}
board.addEventListener('pointerdown',e=>{let el=e.target.closest('.cell');if(!el)return;e.preventDefault();active=true;seen=[];board.querySelectorAll('.hit').forEach(x=>x.classList.remove('hit'));mark(el);board.setPointerCapture(e.pointerId)});board.addEventListener('pointermove',e=>{if(active){let el=document.elementFromPoint(e.clientX,e.clientY)?.closest('.cell');if(el)mark(el)}});board.addEventListener('pointerup',()=>{if(!active)return;active=false;check()});board.addEventListener('pointercancel',()=>{active=false});
function check(){if(seen.length<2)return;let a=seen[0],b=seen[seen.length-1],r0=Math.floor(a/n),c0=a%n,r1=Math.floor(b/n),c1=b%n,dr=Math.sign(r1-r0),dc=Math.sign(c1-c0);if(!(dr===0||dc===0||Math.abs(r1-r0)===Math.abs(c1-c0)))return;let len=Math.max(Math.abs(r1-r0),Math.abs(c1-c0))+1,s='';for(let i=0;i<len;i++)s+=grid[r0+dr*i][c0+dc*i];if(s===word||[...s].reverse().join('')===word){won=true;score++;level=Math.min(18,Math.max(level+1,word.length+1));seconds+=25;document.getElementById('score').textContent='Amaphuzu: '+score;celebrate();show('🎉 Halala, Unqobile, Dlala futhi 🎉','Uthole isikhathi esengeziwe!')} }
function show(msg,extra){document.getElementById('message').textContent=msg;document.getElementById('extra').textContent=extra;document.getElementById('modal').style.display='flex'}function celebrate(){['🎉','✨','🎊','🌟','🎈'].forEach((x,i)=>{let el=document.createElement('div');el.className='float';el.textContent=x;el.style.left=(10+Math.random()*80)+'vw';el.style.bottom='-30px';document.body.appendChild(el);setTimeout(()=>el.remove(),2600)})}
document.getElementById('next').onclick=()=>{if(!won)seconds=60;round()};function tick(){clearInterval(window.timer);document.getElementById('clock').textContent='⏳ '+seconds+' s';window.timer=setInterval(()=>{if(document.getElementById('modal').style.display==='flex')return;seconds--;document.getElementById('clock').textContent='⏳ '+seconds+' s';if(seconds<=0){clearInterval(window.timer);show('Nxese. Ngeshobolo wehlulekile. Kepha ungadlala futhi','Igama obekufanele ulithole: '+word.toUpperCase())}},1000)}round(true);
</script></body></html>'''.replace("__WORDS__", WORDS_JSON)
components.html(GAME_HTML, height=720, scrolling=False)




