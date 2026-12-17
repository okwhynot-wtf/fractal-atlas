'use strict';
const filters=document.querySelector('.controls');
if(filters){
 const items=Array.from(document.querySelectorAll('#gallery .card'));
 const result=document.querySelector('#match-count');
 const input=document.querySelector('#search');
 const buttons=Array.from(filters.querySelectorAll('button[data-filter]'));
 filters.hidden=false;result.hidden=false;
 let active='All';
 function update(){
  let shown=0;
  const q=input.value.toLocaleLowerCase().trim().split(/\s+/u).filter(Boolean);
  for(const item of items){
   const content=item.textContent.toLocaleLowerCase();
   const visible=(active==='All'||active===item.dataset.section)&&q.every(word=>content.includes(word));
   item.hidden=!visible;if(visible)shown++;
  }
  result.textContent=shown?shown+' '+(shown===1?'exhibit':'exhibits'):'No matching exhibits. Try a different term or filter.';
 }
 for(const button of buttons)button.addEventListener('click',()=>{
  active=button.dataset.filter;
  for(const b of buttons)b.setAttribute('aria-pressed',String(b===button));
  update();
 });
 input.addEventListener('input',update);
 update();
}
