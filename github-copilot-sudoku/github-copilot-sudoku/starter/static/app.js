const boardEl=document.querySelector('#board'),statusEl=document.querySelector('#status');
let puzzle=[],solution=[],difficulty='medium',hints=0,seconds=0,ticker;
const fmt=s=>`${Math.floor(s/60)}:${String(s%60).padStart(2,'0')}`;
function startTimer(){clearInterval(ticker);seconds=0;document.querySelector('#timer').textContent='0:00';ticker=setInterval(()=>document.querySelector('#timer').textContent=fmt(++seconds),1000)}
function values(){return [...boardEl.children].map((c,i)=>c.value?+c.value:0).reduce((a,v,i)=>{(a[Math.floor(i/9)]??=[]).push(v);return a},[])}
function conflicts(cell){document.querySelectorAll('.cell').forEach(c=>c.classList.remove('invalid'));if(!cell.value)return;const i=+cell.dataset.i,r=Math.floor(i/9),col=i%9,v=cell.value;document.querySelectorAll('.cell').forEach((c,j)=>{const rr=Math.floor(j/9),cc=j%9;if(j!==i&&c.value===v&&(rr===r||cc===col||(Math.floor(rr/3)===Math.floor(r/3)&&Math.floor(cc/3)===Math.floor(col/3)))){c.classList.add('invalid');cell.classList.add('invalid')}})}
function render(){boardEl.innerHTML='';puzzle.flat().forEach((v,i)=>{const input=document.createElement('input');input.className='cell '+(((Math.floor(i/9/3)+Math.floor((i%9)/3))%2)?'alt':'');input.dataset.i=i;input.inputMode='numeric';input.maxLength=1;input.setAttribute('aria-label',`Row ${Math.floor(i/9)+1}, column ${i%9+1}`);if(v){input.value=v;input.disabled=true;input.classList.add('given')}boardEl.append(input)})}
async function newGame(){difficulty=document.querySelector('#difficulty').value.toLowerCase();statusEl.textContent='Loading…';try{const r=await fetch(`/api/puzzle?difficulty=${difficulty}`),d=await r.json();if(!r.ok)throw Error(d.error);puzzle=d.puzzle;solution=d.solution;hints=0;render();startTimer();statusEl.textContent=''}catch(e){statusEl.textContent=e.message}}
boardEl.addEventListener('input',e=>{if(!e.target.matches('.cell'))return;e.target.value=e.target.value.replace(/[^1-9]/g,'').slice(-1);conflicts(e.target);if(values().flat().every(Boolean))check()});
async function check(){document.querySelectorAll('.cell').forEach(c=>c.classList.remove('invalid'));const r=await fetch('/api/check',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({board:values(),solution})}),d=await r.json();d.incorrect?.forEach(([row,col])=>boardEl.children[row*9+col].classList.add('invalid'));statusEl.textContent=d.complete?'Congratulations! Puzzle solved.':d.incorrect?.length?'Some entries need attention.':'No incorrect filled cells.';if(d.complete){clearInterval(ticker);saveScore()}}
function hint(){const empty=[...boardEl.children].filter(c=>!c.value&&!c.disabled);if(!empty.length)return;const cell=empty[Math.floor(Math.random()*empty.length)],i=+cell.dataset.i;cell.value=solution[Math.floor(i/9)][i%9];cell.disabled=true;cell.classList.add('hinted');hints++}
function saveScore() {
    const scores = JSON.parse(
        localStorage.getItem("sudokuScores") || "[]"
    );

    scores.push({
        name: "Test Player",
        time: seconds,
        difficulty: difficulty,
        hints: hints
    });

    scores.sort((a, b) => a.time - b.time);

    localStorage.setItem(
        "sudokuScores",
        JSON.stringify(scores.slice(0, 10))
    );

    showScores();
}
function showScores(){const scores=JSON.parse(localStorage.getItem('sudokuScores')||'[]');document.querySelector('#scores').innerHTML=scores.map((s,i)=>`<tr><td>${i+1}</td><td>${s.name.replace(/[<>&]/g,'')}</td><td>${fmt(s.time)}</td><td>${s.difficulty}</td><td>${s.hints}</td></tr>`).join('')||'<tr><td colspan="5">No completed games yet</td></tr>'}
document.querySelector('#new').onclick=newGame;document.querySelector('#check').onclick=check;document.querySelector('#hint').onclick=hint;document.querySelector('#theme').onclick=()=>{document.body.classList.toggle('dark');localStorage.setItem('sudokuTheme',document.body.classList.contains('dark')?'dark':'light')};if(localStorage.getItem('sudokuTheme')==='dark')document.body.classList.add('dark');showScores();newGame();
