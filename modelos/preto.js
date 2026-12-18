() => {
 const hex=s=>{const m=s.match(/\d+(\.\d+)?/g);if(!m)return null;if(m.length>3&&+m[3]===0)return 'transparent';return '#'+m.slice(0,3).map(x=>(+x).toString(16).padStart(2,'0')).join('').toUpperCase()};
 const FG={'#14245E':'#FFFFFF','#1C3AA9':'#F9B21B','#6E1A24':'#FFFFFF','#141414':'#FFFFFF','#333333':'#C9C9C9','#9A9A9A':'#6F6F6F','#005F73':'#A9D3F0','#5D7CD6':'#A9D3F0'};
 const BG={'#14245E':'#F9B21B','#1C3AA9':'#F9B21B','#5D7CD6':'#A9D3F0','#FFFFFF':'#141414','#6E1A24':'#FFFFFF','#F9B21B':'#F9B21B'};
 document.querySelectorAll('.m').forEach(m=>{
   const photo=m.id==='m2';
   m.style.backgroundColor='#141414'; if(!photo) m.style.backgroundImage='none'; else {m.style.filter='';}
   m.style.color='#FFFFFF';
   m.querySelectorAll('*').forEach(e=>{
     const cs=getComputedStyle(e);
     const c=hex(cs.color); if(FG[c]) e.style.color=FG[c];
     const b=hex(cs.backgroundColor); if(!e.closest('#sm')&&b&&b!=='transparent'&&BG[b]){ e.style.backgroundColor=BG[b]; if(BG[b]==='#F9B21B'||BG[b]==='#A9D3F0'||BG[b]==='#FFFFFF'){e.style.color='#141414'; e.querySelectorAll('*').forEach(x=>x.style.color='#141414');} }
     ['borderTopColor','borderBottomColor','borderLeftColor','borderRightColor'].forEach(k=>{const v=hex(cs[k]); if(v==='#14245E'||v==='#6E1A24'||v==='#141414') e.style[k]='#FFFFFF';});
     if(e instanceof SVGElement){
       const f=e.getAttribute('fill'), s=e.getAttribute('stroke');
       if(f && FG[f.toUpperCase()]) e.setAttribute('fill',FG[f.toUpperCase()]);
       if(s && FG[s.toUpperCase()]) e.setAttribute('stroke',FG[s.toUpperCase()]);
     }
     if(cs.boxShadow.includes('246, 190, 152')) e.style.boxShadow='0 0 0 8px #141414,0 0 0 12px #C0272D';
   });
   if(photo){ const ov=m.firstElementChild; ov.style.background='linear-gradient(180deg,rgba(20,20,20,.45) 0%,rgba(20,20,20,.1) 30%,rgba(20,20,20,.88) 62%,rgba(20,20,20,.97) 100%)'; m.style.backgroundBlendMode='luminosity'; }
 });
}
