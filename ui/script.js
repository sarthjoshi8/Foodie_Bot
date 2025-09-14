async function sendMessage(){
  let msg = document.getElementById('msg').value;
  if(!msg) return;
  append('You', msg, 'user');
  document.getElementById('msg').value='';
  let res = await fetch('/api/chat', {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:msg})});
  let js = await res.json();
  append('FoodieBot', js.reply, 'bot');
  document.getElementById('recommendations').innerText = 'Interest score: ' + js.interest_score + '%';
}
function append(who,msg,cls){ let d = document.createElement('div'); d.className='msg '+(cls||''); d.innerHTML='<strong>'+who+':</strong> '+msg; document.getElementById('chat').appendChild(d); document.getElementById('chat').scrollTop = document.getElementById('chat').scrollHeight; }
document.getElementById('send').addEventListener('click', sendMessage);
document.getElementById('msg').addEventListener('keydown', (e)=>{ if(e.key==='Enter') sendMessage(); });
