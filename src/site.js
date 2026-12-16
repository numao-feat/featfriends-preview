/* 全ページ共通 */
{
const $=id=>document.getElementById(id);
const C=['#C6F73B','#1F2FE6','#EE3BD6','#FFFFFF','#C6F73B','#E8362A','#1F2FE6','#C6F73B','#EE3BD6'];
document.querySelectorAll('.mk').forEach(m=>m.innerHTML=C.map(c=>`<i style="background:${c}"></i>`).join(''));

/* 1字ずつ分ける */
window.ffChars=el=>{const t=el.textContent;el.setAttribute('aria-label',t);let i=0;el.innerHTML=t.split(' ').map(w=>`<span class="w" aria-hidden="true">${[...w].map(c=>`<span class="ch" style="transition-delay:${(i++)*.04}s">${c}</span>`).join('')}</span>`).join(' ')};
document.querySelectorAll('.chars').forEach(ffChars);

/* メニュー（スマホ） */
const mb=$('mbtn'),nav=$('nav');
if(mb)mb.onclick=()=>{const o=nav.classList.toggle('open');mb.setAttribute('aria-expanded',o)};

/* 画面に入ったら表示する。埋め込みの枠の中でも、WIXのページのスクロールに合わせて動く */
const els=[...document.querySelectorAll('.chars,.abg,.rv')];
if('IntersectionObserver' in window){
  /* 速くスクロールして飛ばされたものも出るように、入ったものより上はすべて出す */
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const i=els.indexOf(e.target);els.slice(0,i+1).forEach(x=>{x.classList.add('on');io.unobserve(x)})}}),{threshold:.12});
  els.forEach(el=>io.observe(el));
}else els.forEach(el=>el.classList.add('on'));
}
