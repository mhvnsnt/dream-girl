export const schema={a:'f32',b:'f32',f:'f32',age:'f32',cx:'f32',cy:'f32',scale:'f32',open:'f32',px:'f32',py:'f32'}/* wave3: px/py = smoothed pointer parallax -1..1 (diary.js) */
export const local=true
export const textures={bedroom:{source:'cdn/value.2f0b580544566a0cec05e91288222c1e60f1fee690b14b498a5ad88147d58df9.jpg'}/* dressing 2026-12-20: dressed real 3D bedroom plate (spawn/diary-hub/dressing/bedroom_plate_dressing_v2_20261220.jpg, sha256 = the value hash above). Upload that exact file to Spawn (Savi round, spawn/diary-hub/dressing/SAVI_BRIEF.md) BEFORE syncing this book.js to Spawn; rollback = wave1b plate cdn/value.49b8c7030c573ab8fd3ef45faa9a98bd9c8d303f57cc7f8ebe95a12bf012f84e.jpg, then original cdn/value.fb85b7759a7f064c567e0525bad85fda1fb31d551417a9e48dc84c6e9ab1c9d6.jpg. */,paper:{source:[
'cdn/value.f8cb2370e078ae883f36e2cf26723558eee0de6a782fcc03346b9d7a97406c8d.webp',
'cdn/value.f8cb2370e078ae883f36e2cf26723558eee0de6a782fcc03346b9d7a97406c8d.webp',
'cdn/value.2bab4ed30b2c2fd72c93d28478f9ec579978c01bb8e92a3d13539420b5a5f0c0.webp',
'cdn/value.6aab983989d102498ba60e7998170cd6a75f7b240bdb2c502a506d21fad809de.webp',
'cdn/value.d61784e751f3348474f87a80b31d26c83b35861c5c4aca2785555e02e13c7629.webp',
'cdn/value.0f1e91c82c887da70f776c070bfb8a424cedf4be1736c4f09325003da3398c36.webp',
'cdn/value.3a1d14cf02fb496bb58a7ac20f4477873cc640408e34b112bb7dbc7936876735.webp',
'cdn/value.29cd44679e0f6fd2cc7dbddc021b115521b2c8e0106b62469d8df6815e322247.webp',
'cdn/value.b1f4fd742af08af7fac5b4b3c99dad414fa9bbffc5c591790fdc011e7ca7777f.webp',
'cdn/value.7dba43c6d8b5ae0156b92553482349279a24f87555c028d9bc71c0ca289b8a27.webp',
'cdn/value.32f1431e07ef047681777c0a5aaa5dee4d915ce2f7acffa636b7a105a8f15683.webp',
'cdn/value.73b58e95df1183fb02002495af9dd4d2e60ea6b9de9742e593b6871a392b170a.webp',
'cdn/value.2694ea23e935b9865abaa8793fac8da482e469d6f5acd8ac13bee62c3a324d91.webp',
'cdn/value.309babe437bca79dffb0fdaa83f70cddf51559e9440cd695abc594a5609619b6.webp',
'cdn/value.67e418a6555fda39101b1038871a30bbadf29ac0b6e78e2db69b9702a7282610.webp',
'cdn/value.db8aeef10f8e0f59c63ac1d2a98901b25c09fd1c7bca356562ed0a4685d16776.webp',
'cdn/value.3d18be68704c5c0c88b55f85714e3f3b979e96942174e6d0ea20d210cd18002f.webp',
'cdn/value.7fcf434a08035a460650a316bda7a1500a42fb48836c9fdad601a59e2c51ca42.webp',
'cdn/value.afe687e5df398d66e687017d70253aaee9edd201b350aba1badbb31d3386c3de.webp',
'cdn/value.221764c76b8f70659ee893f2ff5e1458dc5eac797aa93d1373c780d491a9322f.webp',
'cdn/value.d315d4080105c8a1196077d2cca3202156c3b8c67ba1781210a62ee2f05c6e7a.webp',
'cdn/value.90efea33469139641d4e15a09f9faeddd8c89e5580c11432d2cf30653cdef8b8.webp',
'cdn/value.eda67b1aaa1b2ebc7f410a22b7481e264ba5b3ffb41b7fec98bb7da4c1f86ebb.webp',
'cdn/value.4db0c835c743e9b47ce7c3d3bf0122f720472093d596e4ffce0d3c058f318f71.webp',
'cdn/value.c1d6b8f702fda41fbec49915f10a382b322d2debec38f48b54a9d8f3e24032e2.webp',
'cdn/value.02538f8989432925aa61feba106900372724592f3c73fcdf295b3394972fe12e.webp',
'cdn/value.6dc6be0f39494b66d3f5f0622e1d3065b3fba8cf446f5608cb6e33d149643ee0.webp',
'cdn/value.271fe45bc05034de970d1e1f3f978443ca9cf4dd7bc30137b7c0050cc5f571ad.webp',
]}}
export const vertexCount=6*96*12
export const instances=5
export const bounds=100
export const shader=`
struct VertexOutput{at:vec3f,uv:vec2f,face:f32,bend:f32}
fn vertex(v:VertexInput,k:Thing,i:u32)->VertexOutput{
 var c:VertexOutput;let j=v.vertexIndex/6u;
 let uv=(vec2f(f32(j%96u),f32(j/96u))+array<vec2f,6>(vec2f(0,0),vec2f(1,0),vec2f(1,1),vec2f(0,0),vec2f(1,1),vec2f(0,1))[v.vertexIndex%6u])/vec2f(96,12);
 let s=book_scale(k);let center=vec2f(book_cx(k),book_cy(k));let a=min(book_a(k),book_b(k));let b=max(book_a(k),book_b(k));let f=select(1.-book_f(k),book_f(k),book_b(k)>=book_a(k));
 c.uv=uv;c.face=-1.;c.bend=0.;
 if(i==0u){c.at=vec3f((uv-.5)*vec2f(60,-14),-1.);c.uv=(c.at.xy-center)*vec2f(1,-1)/s;return c;}
 var x=.8*uv.x;var y=.5-uv.y;var z=.01;
 if(i==1u){x-=.8;c.face=2.*a;}
 if(i==2u){c.face=2.*b+1.;}
 if(i==3u){c.face=27.;x+=.14;z=0.;if(book_open(k)<.05){c.face=-2.;}}
 if(i==4u){
 let h=sin(f*3.14159265);let radius=h*select(2.6,.45,a==0.)*mix(1.35,.78,h);/* wave2 paper stiffness: flatter/stiffer at lift+settle, tighter curl mid-bend */
 let ang=3.14159265*f-radius*.5+h*(uv.y-.5)*.35;
 let theta=ang+radius*uv.x;
 var lift=0.;if(radius>.001){x=.8*(sin(theta)-sin(ang))/radius;lift=.8*(cos(ang)-cos(theta))/radius;}else{x=select(x,-x,f>.5);}
 z=.03+lift*s;y=y*(1.+lift*.25)+lift*.19;x*=1.+lift*.2;
 c.bend=theta;c.face=2.*a+1.;
 if(a==b){c.face=-2.;}}
 c.at=vec3f(center+s*vec2f(x*(1.-.075*y),y+.025*x),z);return c;
}
fn fragment(c:VertexOutput)->vec4f{
 let k=c.thing;var uv=c.uv;var id=i32(round(c.face));if(id>=0&&c.instanceIndex==4u&&c.bend>1.570796){id=i32(2.*max(book_a(k),book_b(k)));uv.x=1.-uv.x;}let op=book_open(k);
 if(id== -2 || (id==0 && c.instanceIndex==1u)){discard;}
 if(id<0){let bg=bedroom(vec2f(.5)+c.at.xy*vec2f(.05625,-.1)+vec2f(book_px(k)*.006,book_py(k)*.004)).rgb;/* wave3: bedroom is the far layer, moves least */
 let q=vec2f(uv.x/(1.+.075*uv.y),uv.y+.025*uv.x);let dist=max(abs(q.y-.018)-.514,abs(q.x-.4*(1.-op))-.4*(1.+op)-.014);
 var col=bg*(1.-.52*exp(-max(0.,dist)*28.));if(dist<0.){col=vec3f(.59,.075,.22);}if(dist< -.009){col=vec3f(.98,.66,.68)*(.82+.18*sin(q.y*1350.));}return vec4f(col,1.);}
 var col=paper(uv,id);if(col.a<.4){discard;}
 var rgb=col.rgb;
 if(id==27){return vec4f(rgb,1.);}
 if(id==1 && length(max(abs(uv-.5)-.462,vec2f(0)))>.038){discard;}
 let turn=book_a(k)!=book_b(k);let target=i32(book_b(k))*2;
 let age=select(book_age(k),select(3.,0.,id==target||id==target+1),turn);
 if(id>=4&&id<18&&id%2==0){let p=uv+vec2f(.011*sin(camera.time*1.9)*(1.-uv.y)+book_px(k)*.02,book_py(k)*.012*(1.-uv.y));let art=paper(p,20+(id-4)/2);let artshadow=paper(p+vec2f(.012,-.014),20+(id-4)/2);rgb=rgb*(1.-.35*artshadow.a*(1.-art.a));/* wave3 cast presence: supplied figure is the near layer (parallax + soft alpha shadow on the page), art itself unchanged */let bloom=smoothstep(.0,.42,age*1.12-length(uv-vec2f(.46,.34))*.91);
 let gray=dot(art.rgb,vec3f(.21,.72,.07));let dots=.78+.22*sin(uv.x*380.)*sin(uv.y*480.);
 rgb=mix(mix(vec3f(dot(rgb,vec3f(.33)))*vec3f(1.,.87,.9),rgb,bloom),mix(vec3f(gray*dots),art.rgb,bloom),art.a);}
 if(id==18||id==19){let d=uv.x+uv.y*.35-fract(camera.time*.14)*1.6+.3;rgb+=vec3f(.10,.07,.14)*exp(-d*d*36.);}/* wave3: locked Valerie page gets a slow lavender light sweep only - silhouette/lock/no likeness art unchanged */
 let gutter=select(uv.x,1.-uv.x,id%2==0);let shade=select(1.-.47*exp(-gutter*34.),1.,id==1);
 let bendshade=1.-.5*abs(sin(c.bend));let sheen=.14*exp(-abs(c.bend-1.570796)*2.4);return vec4f(rgb*shade*bendshade+vec3f(sheen),1.);/* wave2: light sheen at peak bend */
}`
