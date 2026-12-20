import {sound} from 'lib/sound'
const eye=spawn({view:true,at:[1,0,0,8],camera:0,size:[16,10,20],rotation:[0,0,0]})
const page=spawn({at:[1,0,0,0],size:[30,30,6],book:{}})
// Wave 2 page physics (2026-12-20): the flip is a paper-stiffness spring,
// not a fixed smoothstep. t is page travel 0..1, v its velocity; stiffness
// K and damping C give a fast lift, a bend-heavy middle and a soft settle
// with a small overshoot the shader clamps. Crackle is fired at bend
// thresholds (f=.18/.5/.82) with gain from bend rate, so sound follows the
// bend instead of playing once at the tap. Same constants are simulated in
// spawn/diary-hub/wave2/page_physics_proof.py for proof.
const K=38,C=11,CRACKLE=[.18,.5,.82]
let n=0,to=0,t=1,v=0,age=0,down=false,x=0,y=0,crackle=0,px=0,py=0
function flip(a,boost=0){if(t<1||a===n||a<0||a>9)return;to=a;t=0;v=boost;crackle=0}
export function step(dt){
 const w=canvas.width,h=canvas.height,r=w/h
 eye.size.x=10*r
 if(t<1||v!==0){const sub=Math.min(4,Math.max(1,Math.round(dt*240))),sdt=dt/sub
  for(let i=0;i<sub;i++){v+=(K*(1-t)-C*v)*sdt;t+=v*sdt}
  if(Math.abs(1-t)<.001&&Math.abs(v)<.02){t=1;v=0}}
 age+=dt
 if(t===1&&n!==to){n=to;age=0}
 let f=Math.min(1,Math.max(0,t*t*(3-2*t))),open=n===0?(to===0?0:f):to===0?1-f:1
 // bend proxy = sin(pi f); crackle when the bend crosses each threshold,
 // gain scaled by how fast the page is travelling through the bend
 while(crackle<CRACKLE.length&&f>=CRACKLE[crackle]&&n!==to){
  sound('cdn/sfx-soft-paper-page-turn-flutter.mp3',null,{gain:Math.min(.6,.16+.11*Math.abs(v))});crackle++}
 const area=Math.min(canvas.safeArea[2],w-(w<650?54:0));let scale=Math.min(7.22,(area/h*10)/(.93+.9*open)),cx=(canvas.safeArea[0]+area/2-w/2)*10/h-scale*(.4-.34*open),cy=-.65
 // Wave 3 cast presence: smoothed pointer parallax -1..1; book.js moves
 // bedroom least, page not at all, supplied figure most (near layer).
 const tx=Math.max(-1,Math.min(1,((pointer.x||w/2)/w-.5)*2)),ty=Math.max(-1,Math.min(1,((pointer.y||h/2)/h-.5)*2)),ease=Math.min(1,dt*5)
 px+=(tx-px)*ease;py+=(ty-py)*ease
 Object.assign(page.book,{a:n,b:to,f,age,cx,cy,scale,open,px,py})
 for(const o of having('keys','player'))if(o.player===me){let k=o.keys;if(k.back.pressed)flip(n?n-1:1);if(k.next.pressed||k.open.pressed||(!n&&k.other.pressed))flip(n+1);if(k.home.pressed)flip(n===1?0:1)}
 const pick=(px,py)=>{let u=((px-w/2)*10/h-cx)/scale,vv=((py-h/2)*10/h+cy)/scale+.5+.025*u;u/=1+.075*(vv-.5);return[u,vv]}
 // Tab interaction: pressing a coloured edge tab starts the turn on the
 // press (with a velocity boost, like flicking the tab), not on release.
 if(pointer.down&&!down){x=pointer.x;y=pointer.y;const[u,vv]=pick(x,y)
  if(n&&u>.79&&u<1.04&&vv>=0&&vv<1)flip(2+Math.floor(vv*8),1.2)}
 if(!pointer.down&&down){let dx=pointer.x-x;const[u,vv]=pick(x,y)
  if(!n)flip(1);else if(Math.abs(dx)>28)flip(n+(dx<0?1:-1),Math.min(2.2,Math.abs(dx)/90));else if(vv>=0&&vv<1){if(u>.79&&u<1.04)flip(2+Math.floor(vv*8));else if(n===1&&u>0&&vv>.19&&vv<.945)flip(2+Math.min(7,Math.floor((vv-.19)/.094)));else if(n>1&&vv>.8&&u>0&&u<.46)flip(1);else flip(n+(u<0?-1:1))}}
 down=pointer.down
}
