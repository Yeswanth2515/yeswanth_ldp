const input = document.getElementById("username");

const output = document.getElementById("output");

const localSave = document.getElementById("localSave");
const localGet = document.getElementById("localGet");
const localDelete = document.getElementById("localDelete");

const sessionSave = document.getElementById("sessionSave");
const sessionGet = document.getElementById("sessionGet");
const sessionDelete = document.getElementById("sessionDelete");

const cookieSave = document.getElementById("cookieSave");
const cookieGet = document.getElementById("cookieGet");
const cookieDelete = document.getElementById("cookieDelete");

const dbSave = document.getElementById("dbSave");
const dbGet = document.getElementById("dbGet");
const dbDelete = document.getElementById("dbDelete");


let db;
const request = indexedDB.open("StudentDB", 1);
request.onupgradeneeded = function(event){
    db = event.target.result;
    db.createObjectStore("students", {
        keyPath: "id"
    });
};
request.onsuccess = function(event){
    db = event.target.result;
    console.log("Database Opened");
};

localSave.addEventListener('click',()=>{
    const name=input.value;
    localStorage.setItem("username", name);
    output.innerText = "Saved in Local Storage";
})
localGet.addEventListener('click',()=>{
    name=localStorage.getItem('username')
    output.innerText=name
})
localDelete.addEventListener('click',()=>{
    localStorage.removeItem('username')
    output.innerText='Deleted from local storage'
})
sessionSave.addEventListener("click", () => {
    const name = input.value;
    sessionStorage.setItem("username", name);
    output.innerText = "Saved in Session Storage";
})
sessionGet.addEventListener("click", () => {
    const data = sessionStorage.getItem("username");
    output.innerText = data;
})
sessionDelete.addEventListener("click", () => {
    sessionStorage.removeItem("username");
    output.innerText = "Session Storage Deleted";
})
cookieSave.addEventListener("click", () => {
    const name = input.value;
    document.cookie = `username=${name}; max-age=3600`;
    output.innerText = "Cookie Saved";
});
cookieGet.addEventListener('click',()=>{
    const cookies = document.cookie;
    const cookieArray = cookies.split("; ");
    let username = "Not Found";
    cookieArray.forEach((cookie) => {
        const [key, value] = cookie.split("=");
        if (key === "username") {
            username = value;
        }
    });
    output.innerText = username;
})
cookieDelete.addEventListener('click',()=>{
    document.cookie='username=;max-age=0';
    output.innerText='Cookie deleted'
})
dbSave.addEventListener("click", () => {
    const transaction = db.transaction(
        "students",
        "readwrite"
    );
    const store = transaction.objectStore("students");
    store.put({
        id: 1,
        name: input.value
    });
    output.innerText = "Saved";
});
dbGet.addEventListener("click", () => {
    const transaction = db.transaction(
        "students",
        "readonly"
    );
    const store = transaction.objectStore("students");
    const request = store.get(1);
    request.onsuccess = function(){
        output.innerText = request.result.name;
    };
});
dbDelete.addEventListener("click", () => {
    const transaction = db.transaction(
        "students",
        "readwrite"
    );
    const store = transaction.objectStore("students");
    store.delete(1);
    output.innerText = "Deleted";
});


const localScore=document.getElementById('local')
const sessionScore=document.getElementById('session')
const increment=document.getElementById('increment')

let localCount=Number(localStorage.getItem('localCount'))||0;
let sessionCount=Number(sessionStorage.getItem("sessionCount"))||0;

localScore.innerText=`Local Score : ${localCount}`;
sessionScore.innerText = `Session Score : ${sessionCount}`;

increment.addEventListener("click", () => {
    localCount++;
    sessionCount++;
    localStorage.setItem("localCount", localCount);
    sessionStorage.setItem("sessionCount", sessionCount);
    localScore.innerText = `Local Score : ${localCount}`;
    sessionScore.innerText = `Session Score : ${sessionCount}`;
});