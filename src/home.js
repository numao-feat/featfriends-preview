/* Home：KV */
{
const $=id=>document.getElementById(id);
ffChars($('giant'));ffChars($('giant2'));
const hero=$('top'),kvh=hero.querySelector('.kvh'),sg=hero.querySelector('.sign'),st=hero.querySelector('.kvnews'),lg=hero.querySelector('.kvlogo');
/* KVの配置：見出しの大きさと標識の位置・大きさを画面に合わせて決める。
   標識の画像は下6.4%が支柱だけなので、その部分だけを帯の下に隠す。
   埋め込みの枠は縦に長いので、縦長レイアウトへの切り替えは幅（860px以下）で判断する。 */
const TAIL=.064,AR=973/992;
const fit=()=>{
  const cw=document.documentElement.clientWidth,pad=Math.max(cw*.04,16);
  const top0=hero.getBoundingClientRect().top;
  const stripTop=st.getBoundingClientRect().top-top0,hdr=80;
  const tall=cw<=860;
  const place=(t,maxW)=>{let h=(stripTop-t)/(1-TAIL*.85);let w=h*AR;if(w>maxW){w=maxW;h=w/AR}const y=stripTop+h*TAIL*.85-h;sg.style.height=h+'px';sg.style.width=w+'px';sg.style.top=y+'px';return w};
  kvh.style.fontSize='100px';const gw=$('giant').getBoundingClientRect().width;if(!gw)return;
  if(tall){
    kvh.style.fontSize=Math.max(36,Math.min(200,100*(cw-pad*2-4)/gw))+'px';
    const lb=lg.getBoundingClientRect().bottom-top0-(hero.classList.contains('in')?0:16);
    const w=place(lb+18,cw*.94);sg.style.left=(cw-w)/2+'px';sg.style.right='auto';
  }else{
    const w=place(hdr+16,cw*.56);sg.style.left='auto';sg.style.right=pad+'px';
    const room=cw-pad-w-pad+24;kvh.style.fontSize=Math.max(36,Math.min(260,100*room/gw))+'px';
  }
};
new ResizeObserver(()=>requestAnimationFrame(fit)).observe(hero);
if(document.fonts){document.fonts.load('700 100px "Space Grotesk"').then(fit);document.fonts.addEventListener('loadingdone',fit)}
addEventListener('load',fit);fit();
/* 最新ニュースを5秒ごとに切り替える（カーソルを置くと止まる） */
const L=$('knL'),items=L?[...L.children]:[],bar=$('knB'),num=$('knI');let k=0,timer=null;
const show=n=>{items[k].classList.remove('on');items[k].classList.add('out');const old=items[k];setTimeout(()=>old.classList.remove('out'),700);
  k=(n+items.length)%items.length;items[k].classList.add('on');num.textContent=String(k+1).padStart(2,'0');bar.classList.remove('go');void bar.offsetWidth;bar.classList.add('go')};
const play=()=>{if(items.length<2||matchMedia('(prefers-reduced-motion: reduce)').matches)return;clearInterval(timer);bar.classList.remove('go');void bar.offsetWidth;bar.classList.add('go');timer=setInterval(()=>show(k+1),5000)};
const stop=()=>{clearInterval(timer);bar.classList.remove('go')};
if(L){const kv=L.closest('.kvnews');kv.addEventListener('mouseenter',stop);kv.addEventListener('mouseleave',play);kv.addEventListener('focusin',stop);kv.addEventListener('focusout',play);play()}
/* 見出しがせり上がる */
setTimeout(()=>{hero.classList.add('in');setTimeout(fit,900)},250);
}
