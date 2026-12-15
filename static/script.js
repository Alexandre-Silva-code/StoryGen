const $ = id => document.getElementById(id);
function elemento(tag, texto, classe) {
  const e = document.createElement(tag); e.textContent = texto;
  if (classe) e.className = classe; return e;
}
function arvore(no) {
  const li = document.createElement('li');
  li.append(elemento('span', no.texto.trim() || '␣', 'node'+(no.terminal?' terminal':'')));
  if(no.filhos.length){const ul=document.createElement('ul');no.filhos.forEach(f=>ul.append(arvore(f)));li.append(ul);}
  return li;
}
$('form').addEventListener('submit', async e=>{
  e.preventDefault(); $('erro').textContent=''; $('status').textContent='';
  try {
    const resposta=await fetch('/gerar',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({genero:$('genero').value,tamanho:$('tamanho').value,personagem:$('personagem').value,lugar:$('lugar').value})});
    const d=await resposta.json(); if(!resposta.ok) throw Error(d.erro);
    $('historia').textContent=d.historia;
    $('regras').replaceChildren(...Object.entries(d.gramatica).map(([s,p])=>elemento('div',s+' → '+p.join(' | '))));
    $('passos').replaceChildren(...d.passos.map(p=>{const li=elemento('li',p.regra);li.append(elemento('span',p.forma));return li;}));
    const ul=document.createElement('ul');ul.append(arvore(d.arvore));$('arvore').replaceChildren(ul);$('resultado').hidden=false;
  } catch(e){$('erro').textContent=e.message;}
});
$('copiar').addEventListener('click',async()=>{try{await navigator.clipboard.writeText($('historia').textContent);$('status').textContent='Copiado!';}catch(e){$('status').textContent='Selecione o texto para copiar manualmente.';}});
