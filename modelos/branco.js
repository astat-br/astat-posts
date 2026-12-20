() => {
 const hex=s=>{const m=s.match(/\d+(\.\d+)?/g);if(!m)return null;if(m.length>3&&+m[3]===0)return 'transparent';return '#'+m.slice(0,3).map(x=>(+x).toString(16).padStart(2,'0')).join('').toUpperCase()};
 // texto e traço em fundo branco: branco vira tinta; amarelo vira azul-marinho (amarelo some no branco); cinzas claros escurecem
 const FG={'#FFFFFF':'#141414','#F9B21B':'#14245E','#A9D3F0':'#005F73','#C9C9C9':'#33384A','#DCE1F0':'#33384A','#C9D0E6':'#5E6372','#6F6F6F':'#5E6372'};
 document.querySelectorAll('.m').forEach(m=>{
   const id=m.id, photo=id==='m2';
   m.style.backgroundColor='#FFFFFF'; m.style.color='#141414';
   if(photo){ m.style.backgroundImage='none';
     const ph=document.createElement('div'); ph.style.cssText='position:absolute;left:80px;right:80px;top:150px;height:560px;border-radius:18px;background:#14245E url(aerial_duo_navy.jpg) center/cover';
     m.insertBefore(ph,m.firstChild); }
   m.querySelectorAll('*').forEach(e=>{ if(getComputedStyle(e).backgroundImage.includes('gradient')) e.style.display='none'; });
   if(photo){ const t=m.querySelector('div[style*="top:700px"]'); if(t) t.style.top='760px'; }
   const escuro=e=>{let x=e; while(x&&x!==m){const b=hex(getComputedStyle(x).backgroundColor); if(b&&b!=='transparent') return ['#14245E','#1C3AA9','#005F73','#C0272D','#0B4D35','#6E1A24','#141414','#3A4C8A','#2E4FC4'].includes(b) || x.style.background.includes('url'); x=x.parentElement;} return false;};
   m.querySelectorAll('*').forEach(e=>{
     const cs=getComputedStyle(e); if(escuro(e) && !(e instanceof SVGElement)) return;
     const c=hex(cs.color); if(FG[c] && !(photo && e.closest('.keep'))) e.style.color=FG[c];
     const b=hex(cs.backgroundColor); if(b==='#FFFFFF' && e!==m && getComputedStyle(e).borderTopWidth==='0px' && m.id!=='m4' && m.id!=='m8') e.style.backgroundColor='#F3F5FB';
     ['borderTopColor','borderBottomColor','borderLeftColor','borderRightColor'].forEach(k=>{const v=hex(cs[k]); if(v==='#FFFFFF') e.style[k]='#141414'; if(v==='#F9B21B') e.style[k]='#14245E';});
     if(id==='m8'){ const bb=hex(cs.backgroundColor); if(bb==='#F9B21B') e.style.backgroundColor='#C0272D'; if(bb==='#FFFFFF' || (cs.backgroundColor.startsWith('rgba(255, 255, 255'))) e.style.backgroundColor = e.getBoundingClientRect().height<=5 ? '#D5DAE6' : '#14245E'; }
     if(e instanceof SVGElement){
       const f=(e.getAttribute('fill')||'').toUpperCase(), s=(e.getAttribute('stroke')||'').toUpperCase();
       if(f==='#FFFFFF'||f==='#FFF'||f==='WHITE') e.setAttribute('fill','#141414');
       if(s==='#FFFFFF'||s==='#FFF'||s==='WHITE') e.setAttribute('stroke','#141414');
       if(f==='#F9B21B') e.setAttribute('fill', id==='m7'?'#C0272D':'#14245E');
       if(s==='#F9B21B') e.setAttribute('stroke', id==='m7'?'#C0272D':'#14245E');
     }
   });
   // destaque único em vermelho no modelo 7 (o número final)
   if(id==='m7') m.querySelectorAll('*').forEach(e=>{ if(hex(getComputedStyle(e).color)==='#14245E' && /1,09/.test(e.textContent) && e.children.length===0) e.style.color='#C0272D'; });
 });
}
