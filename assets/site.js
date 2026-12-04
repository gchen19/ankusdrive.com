{
const G=[
 ["gearbox6.jpg","6-speed gearbox, 20 parts","Assembled from agent-built parts and exported to STEP and STL."],
 ["cfd_cavity_field.gif","CFD with OpenFOAM","Lid-driven cavity centre-line landing on Ghia, Ghia and Shin (1982) at Re = 100."],
 ["modal_mode3.gif","FEM modal shapes with CalculiX","Each mode's frequency on a meshed cantilever against closed-form Euler–Bernoulli."],
 ["dogclutch.jpg","Dog clutch, engaged","Collar dogs interleaving gear dogs; the rigid-body sim runs on the exported STEP."],
 ["waveguide_cutoff.gif","Full-wave EM with openEMS","WR-90 transmission collapsing below cutoff, crossing at the exact f_c = c/2a."],
 ["thermal_field.gif","Transient thermal with Elmer","Against the one-term Heisler series, with the lumped model visibly wrong at Bi ≈ 1.5."],
 ["fsi_plate_deflection.gif","Fluid–structure interaction","OpenFOAM coupled to CalculiX through preCICE; tip checked against δ = qL⁴/8EI."],
 ["granular_pack_settling.gif","Granular DEM with YADE","The settled pile lands in the random-close-packing window, 0.60 to 0.66."],
 ["studio.jpg","Photoreal studio render","Blender studio scene with per-part appearance for a whole assembly."]
];
const strip=document.getElementById('strip');
strip.innerHTML=G.map(g=>`<figure><div class="im"><img src="assets/${g[0]}" alt="${g[1]}" loading="lazy"></div><figcaption><b>${g[1]}</b><span>${g[2]}</span></figcaption></figure>`).join('');
const step=d=>{const f=strip.querySelector('figure');const w=f?f.getBoundingClientRect().width+18:300;strip.scrollBy({left:d*w,behavior:'smooth'})};
document.getElementById('prev').onclick=()=>step(-1);
document.getElementById('next').onclick=()=>step(1);
strip.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){e.preventDefault();step(1)}if(e.key==='ArrowLeft'){e.preventDefault();step(-1)}});

document.querySelectorAll('.tabs button').forEach(b=>b.onclick=()=>{
 document.querySelectorAll('.tabs button').forEach(x=>x.setAttribute('aria-selected',x===b));
 document.querySelectorAll('.panel').forEach(p=>p.hidden=p.dataset.p!==b.dataset.t);
});

document.querySelectorAll('[data-copy]').forEach(b=>b.onclick=async()=>{
 const t=document.getElementById(b.dataset.copy).textContent.trim();const old=b.textContent;
 try{await navigator.clipboard.writeText(t);b.textContent='Copied'}catch(e){b.textContent='Select to copy'}
 setTimeout(()=>b.textContent=old,1600);
});

const s=document.getElementById('plate');
const draw=()=>{
 const W=s.clientWidth,H=s.clientHeight;if(!W||!H)return;
 const ml=52,mr=28,mt=40,mb=50;
 const k=Math.min((W-ml-mr)/60,(H-mt-mb)/40);
 const pw=60*k,ph=40*k,x0=ml+((W-ml-mr)-pw)/2,y0=mt+((H-mt-mb)-ph)/2;
 const r=2.75*k,X=v=>x0+v*k,Y=v=>y0+v*k;
 const holes=[[5,5],[55,5],[5,35],[55,35]];
 const ink='#1E2A2A',sl='#5E6A78',te='#2E8B84';
 const arr=(x1,y1,x2,y2)=>`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${te}" stroke-width="1.2" marker-start="url(#a)" marker-end="url(#a)"/>`;
 let o=`<defs><marker id="a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 2 10 5 0 8z" fill="${te}"/></marker>
 <pattern id="h" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="${te}" stroke-opacity=".18" stroke-width="3"/></pattern></defs>`;
 o+=`<rect x="${x0}" y="${y0}" width="${pw}" height="${ph}" fill="url(#h)" stroke="${ink}" stroke-width="2"/>`;
 holes.forEach(([a,b])=>{o+=`<circle cx="${X(a)}" cy="${Y(b)}" r="${r}" fill="#F2EFE7" stroke="${ink}" stroke-width="1.8"/>
 <path d="M${X(a)-r-6} ${Y(b)}h${2*r+12}M${X(a)} ${Y(b)-r-6}v${2*r+12}" stroke="${sl}" stroke-width=".9" stroke-dasharray="7 2 1.5 2"/>`});
 const yb=y0+ph+28;
 o+=`<path d="M${x0} ${y0+ph+6}V${yb+6}M${x0+pw} ${y0+ph+6}V${yb+6}" stroke="${sl}" stroke-width=".9"/>`+arr(x0,yb,x0+pw,yb)+`<text x="${x0+pw/2}" y="${yb-6}" text-anchor="middle">60</text>`;
 const xl=x0-30;
 o+=`<path d="M${x0-6} ${y0}H${xl-6}M${x0-6} ${y0+ph}H${xl-6}" stroke="${sl}" stroke-width=".9"/>`+arr(xl,y0,xl,y0+ph)+`<text x="${xl-6}" y="${y0+ph/2+4}" text-anchor="end">40</text>`;
 const yt=y0-16;
 o+=`<path d="M${X(55)} ${Y(5)-r-8}V${yt-5}M${x0+pw} ${y0-4}V${yt-5}" stroke="${sl}" stroke-width=".9"/>`+arr(X(55),yt,x0+pw,yt)+`<text x="${X(55)-6}" y="${yt+4}" text-anchor="end">5</text>`;
 const hx=X(5),hy=Y(35),lx=hx+Math.max(40,pw*.22),ly=y0+ph-Math.min(18,ph*.25);
 const lab=W<420?'4× Ø5.5':'4× Ø5.5 THRU';
 o+=`<path d="M${hx+r*.7} ${hy-r*.7}L${lx} ${ly-r*3}h8" fill="none" stroke="${ink}" stroke-width="1"/><circle cx="${hx+r*.7}" cy="${hy-r*.7}" r="1.8" fill="${ink}"/><text x="${lx+11}" y="${ly-r*3+4}">${lab}</text>`;
 o+=`<text x="${x0+pw-6}" y="${y0+ph-8}" text-anchor="end" fill="${sl}" style="font-size:12px">t = 10</text>`;
 s.innerHTML=`<svg aria-label="Top view of the mounting plate, 60 by 40 mm, four 5.5 mm holes">${o}</svg>`;
};
const ro=new ResizeObserver(draw);ro.observe(s);draw();
}

// results viewer
const CV=[["imager-assembled","Assembled","Assembled: the plate in its nest on the XY stage, the LED arm over the optical axis, the looms under the deck."],
["imager-shelf","On the shelf","On an incubator shelf, with the umbilical through the rear-wall port. The computer stays outside."],
["imager-exploded","Exploded","Exploded: frame, XY stage, nest, plate and lid, and the fixed LED arm."],
["imager-section","Section","Section through the optical axis: objective, fold mirror and focus stage hang fixed under the deck."],
["imager-parts","Printed parts","The fifteen printed parts laid out: deck, X frame, nest, optics body, gantry, panel and the small parts."]];
const cvT=document.getElementById('cv-thumbs'),cvI=document.getElementById('cv-img'),cvC=document.getElementById('cv-cap');
CV.forEach(([f,a,c],i)=>{const b=document.createElement('button');b.setAttribute('aria-label',a);b.setAttribute('aria-pressed',i===0);
b.innerHTML=`<img src="assets/${f}.jpg" alt="" loading="lazy">`;
b.onclick=()=>{cvI.src=`assets/${f}.jpg`;cvI.alt=`Rendered incubator imager: ${a.toLowerCase()}`;cvC.textContent=c;
cvT.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));};cvT.appendChild(b);});

// blog filters
document.querySelectorAll('.chips button').forEach(b=>b.onclick=()=>{const f=b.dataset.f;
document.querySelectorAll('.chips button').forEach(x=>x.setAttribute('aria-pressed',x===b));
document.querySelectorAll('#posts .post').forEach(p=>p.hidden=!(f==='all'||p.dataset.g===f));});
