/* News：タグで絞り込む */
{
const bs=document.querySelectorAll('.flt button'),items=document.querySelectorAll('.ni');
bs.forEach(b=>b.onclick=()=>{
  const t=b.dataset.tag;
  bs.forEach(x=>x.setAttribute('aria-pressed',x===b));
  items.forEach(i=>{i.hidden=!(t==='All'||i.dataset.tag===t);if(!i.hidden)i.classList.add('on')});
});
}
