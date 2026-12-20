import {sound} from 'lib/sound'
const eye=spawn({view:true,at:[1,0,0,8],camera:0,size:[16,10,20],rotation:[0,0,0]})
const page=spawn({at:[1,0,0,0],size:[30,30,6],book:{}})
let n=0,to=0,t=1,age=0,down=false,x=0,y=0
function flip(a){if(t<1||a===n||a<0||a>9)return;to=a;t=0;sound('cdn/sfx-soft-paper-page-turn-flutter.mp3',null,{gain:.5})}
export function step(dt){
 const w=canvas.width,h=canvas.height,r=w/h
 eye.size.x=10*r
 t=Math.min(1,t+dt*1.36);age+=dt
 if(t===1&&n!==to){n=to;age=0}
 let f=t*t*(3-2*t),open=n===0?(to===0?0:f):to===0?1-f:1
 const area=Math.min(canvas.safeArea[2],w-(w<650?54:0));let scale=Math.min(7.22,(area/h*10)/(.93+.9*open)),cx=(canvas.safeArea[0]+area/2-w/2)*10/h-scale*(.4-.34*open),cy=-.65
 Object.assign(page.book,{a:n,b:to,f,age,cx,cy,scale,open})
 for(const o of having('keys','player'))if(o.player===me){let k=o.keys;if(k.back.pressed)flip(n?n-1:1);if(k.next.pressed||k.open.pressed||(!n&&k.other.pressed))flip(n+1);if(k.home.pressed)flip(n===1?0:1)}
 if(pointer.down&&!down){x=pointer.x;y=pointer.y}
 if(!pointer.down&&down){let dx=pointer.x-x,u=((x-w/2)*10/h-cx)/scale,v=((y-h/2)*10/h+cy)/scale+.5+.025*u
 u/=1+.075*(v-.5);if(!n)flip(1);else if(Math.abs(dx)>28)flip(n+(dx<0?1:-1));else if(v>=0&&v<1){if(u>.79&&u<1.04)flip(2+Math.floor(v*8));else if(n===1&&u>0&&v>.19&&v<.945)flip(2+Math.min(7,Math.floor((v-.19)/.094)));else if(n>1&&v>.8&&u>0&&u<.46)flip(1);else flip(n+(u<0?-1:1))}}
 down=pointer.down
}
