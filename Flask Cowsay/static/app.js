const BASE_URL = 'http://127.0.0.1:5000';

async function onclickGet() {
    const msg = document.getElementById('msgGet').value;
    const char = document.getElementById('charGet').value;
    const url = `${BASE_URL}/api/cowsay?char=${char}&msg=${msg}`;
    
    const r = await fetch(url, {
        method: "GET"
    });
    
    const data = await r.json();
    console.log("Resposta:", data);
    
    if(!r.ok) throw new Error(r.status);
    document.getElementById('resultado').innerText = data.art;
    
    
    return r.json();
}
async function onclickPost() {
    const msg = document.getElementById('msgGet').value;
    const char = document.getElementById('charGet').value;
    const url = `${BASE_URL}/api/cowsay`;
    
    const fData = new URLSearchParams();
    fData.append('msg', msg);
    fData.append('char', char);


    const r = await fetch(url, {
        method: "POST",
        body: fData
    });
    if(!r.ok) throw new Error(r.status);
    

    const data = await r.json();
    console.log("Resposta:", data);
    
    document.getElementById('resultado').innerText = data.art;
    
    
    return r.json();
}
// Historico

async function onclickHistory() {
    const url = `${BASE_URL}/api/history`;
    const r = await fetch(url);
    if(!r.ok) throw new Error(r.status);
    return r.json();
}


function render(list,items){
    list.innerHTML="";
    
    if(!items?.length) return list.innerHTML="<li>(vazio)</li>"; // caso o histórico não possua itens imprime (vazio)

    // para cada item do histórico cria um elemento li e adiciona ao ul
    items.forEach(it=>{
        const li=document.createElement("li");
        li.textContent=`${it.when} - ${it.char}: ${it.msg} Metodo: [${it.method}]`;
        list.appendChild(li);
    });
}


document.addEventListener('DOMContentLoaded', () => {
    document.getElementById('btnGet').addEventListener('click', function() {
        onclickGet();
    });
    document.getElementById('btnPost').addEventListener('click', function() {
        onclickPost();
    });
    document.getElementById('btnHistorico').addEventListener('click', async function() {
        render(document.getElementById("historyList"), await onclickHistory());
    });
    
});