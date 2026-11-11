const form=document.getElementById('chat-form');
const input=document.getElementById('message-input');
const sendButton=document.getElementById('send-button');
const messages=document.getElementById('messages');
function now(){return new Date().toLocaleTimeString([],{hour:'2-digit',minute:'2-digit'});}
function addMessage(role,text,payload=null){
  const user=role==='user',row=document.createElement('div');row.className=`message-row ${user?'user-row':'assistant-row'}`;
  const avatar=document.createElement('div');avatar.className=`avatar ${user?'user-avatar':'bot-avatar'}`;avatar.textContent=user?'♙':'✦';
  const content=document.createElement('div');content.className='message-content';
  const bubble=document.createElement('div');bubble.className=`bubble ${user?'user-bubble':'assistant-bubble'}`;bubble.textContent=text;
  if(!user&&payload?.products?.length){const list=document.createElement('div');list.className='product-list';payload.products.forEach(p=>{const card=document.createElement('article');card.className='product-card';const title=document.createElement('h3');title.textContent=p.title||'Unnamed product';card.appendChild(title);const desc=document.createElement('p');desc.className='product-description';desc.textContent=p.description||'';card.appendChild(desc);const meta=document.createElement('div');meta.className='product-meta';[p.price,p.brand,p.category,p.availability].filter(Boolean).forEach(v=>{const pill=document.createElement('span');pill.className='pill';pill.textContent=v;meta.appendChild(pill);});card.appendChild(meta);list.appendChild(card);});bubble.appendChild(list);}
  content.appendChild(bubble);const time=document.createElement('time');time.textContent=now();content.appendChild(time);if(user)row.append(content,avatar);else row.append(avatar,content);messages.appendChild(row);window.scrollTo({top:document.body.scrollHeight,behavior:'smooth'});return row;
}
async function sendMessage(value){const message=value.trim();if(!message)return;addMessage('user',message);input.value='';sendButton.disabled=true;const waiting=addMessage('assistant','Searching the catalogue...');waiting.querySelector('.bubble').classList.add('typing');try{const response=await fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message})});const data=await response.json();waiting.remove();addMessage('assistant',data.reply||'I could not process that request.',data);}catch(e){waiting.remove();addMessage('assistant','I could not reach the server. Check that Flask is running.');console.error(e);}finally{sendButton.disabled=false;input.focus();}}
form.addEventListener('submit',e=>{e.preventDefault();sendMessage(input.value);});
document.querySelectorAll('.suggestion').forEach(b=>b.addEventListener('click',()=>sendMessage(b.dataset.query||'')));
