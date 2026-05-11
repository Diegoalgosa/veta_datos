const reveals=document.querySelectorAll('.reveal');
const io=new IntersectionObserver(entries=>{entries.forEach(e=>{if(e.isIntersecting)e.target.classList.add('visible')})},{threshold:.12});
reveals.forEach(r=>io.observe(r));

document.querySelectorAll('.filter').forEach(btn=>{
  btn.addEventListener('click',()=>{
    document.querySelectorAll('.filter').forEach(b=>b.classList.remove('active'));
    btn.classList.add('active');
    const f=btn.dataset.filter;
    document.querySelectorAll('.product').forEach(card=>{
      card.style.display=(f==='Todos'||card.dataset.type===f)?'block':'none';
    });
  });
});

document.querySelector('.menu')?.addEventListener('click',()=>{
  const links=document.querySelector('.links');
  links.style.display=links.style.display==='flex'?'none':'flex';
  links.style.position='absolute';
  links.style.top='82px';
  links.style.left='0';
  links.style.right='0';
  links.style.flexDirection='column';
  links.style.background='#050e17';
  links.style.padding='24px';
});

document.querySelectorAll('.quote-btn').forEach(btn=>{
  btn.addEventListener('click',()=>{
    const selected=btn.dataset.package;
    const select=document.querySelector('#paqueteSelect');
    if(select) select.value=selected;
    document.querySelector('#contacto')?.scrollIntoView({behavior:'smooth'});
  });
});
