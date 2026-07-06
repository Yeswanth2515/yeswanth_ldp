
//-------------------------------------------------------------------------------------------// GETELEMENTBYID

// let heading=document.getElementById("title")
// console.log(heading)

let heading=document.getElementById("title")
heading.innerText=" the changed one";

//-------------------------------------------------------------------------------------------//GETELEMENTSBYCLASSNAME

// let items=document.getElementsByClassName("text")
// console.log(items)
// console.log(items[0])

// for(let i=0;i<items.length;i++){
//     console.log(items[i].innerHTML)
// }

// items[1].innerText="Python";

//------------------------------------------------------------------------------------------//GETELEMENTSBYTAGNAME
// let headings = document.getElementsByTagName("h2");

// console.log(headings);
// console.log(headings[0].innerText);

//-----------------------------------------------------------------------------------------//QUERYSELECTOR
// let heading = document.querySelector("#title");
// let heading1 = document.querySelector(".text");
// console.log(heading);
// console.log(heading1);

// let button = document.querySelector("button");

// console.log(button);

//-----------------------------------------------------------------------------------------//QUERYSELECTORALL
// let heading1 = document.querySelectorAll(".text");
// console.log(heading1);

// heading1.forEach((heading) =>{console.log(heading.innerText)});

//-----------------------------------------------------------------------------------------//innerHTML
// let box = document.getElementById("box");

// console.log(box.innerHTML);
// box.innerHTML = "<h1>Welcome</h1>";
//-----------------------------------------------------------------------------------------//innerText

// console.log(box.innerText);
// box.innerText="changed welcome"

//-----------------------------------------------------------------------------------------//textContent
// let box1 = document.getElementById("box1");

// console.log(box1.innerHTML);
// console.log(box1.innerText);
// console.log(box1.textContent);


//-----------------------------------------------------------------------------------------//getAttribute
// let link = document.getElementById("link");

// console.log(link.getAttribute("href"));

//-----------------------------------------------------------------------------------------//setAttribute

// link.setAttribute("href", "https://github.com");
// console.log(link.getAttribute("href"));


//-----------------------------------------------------------------------------------------//removeAttribute
// email.removeAttribute('placeholder')

//-----------------------------------------------------------------------------------------//changingstyles
// let heading = document.getElementById("heading");

// heading.style.color = "red";
// heading.style.backgroundColor = "yellow";
// heading.style.textAlign = "center";


//-----------------------------------------------------------------------------------------//createElement
// let heading = document.createElement("h1");

// heading.innerText = "Hello DOM";

// let word = document.createElement('h1')
// word.innerText="New text is added"

// let newtext=document.createElement('h3')
// newtext.innerText='Checking append'


//-----------------------------------------------------------------------------------------//appendChild

// box1.appendChild(heading);
// box1.appendChild(word);
// box1.append(newtext)

//-----------------------------------------------------------------------------------------//append

// let box = document.getElementById("box1");
// box1.append("Hello Hi Hru");

// let h1 = document.createElement("h1");
// h1.innerText = "Heading";

// let p = document.createElement("p");
// p.innerText = "Paragraph";

// document.body.append(h1, p);

//-----------------------------------------------------------------------------------------//remove

// let text = document.getElementById("text1");

// text.remove();

//-----------------------------------------------------------------------------------------//replaceChild


// let newp=document.createElement('p')
// newp.innerText='NEW';
// let rep=document.getElementById('replace')
// let oldp=document.getElementById('old')
// rep.replaceChild(newp,oldp)


//-----------------------------------------------------------------------------------------//EVENTHANDLING
//-----------------------------------------------------------------------------------------//onclick()

// let button = document.getElementById("btn");

// button.onclick=function(){
//     document.body.style.backgroundColor='red';
// }

//-----------------------------------------------------------------------------------------//addEventListener()
// let button = document.getElementById("btn");
// button.addEventListener('click',()=>{
//     btn.style.backgroundColor='green';
// })
// button.addEventListener("mouseover",()=>{
//     btn.style.backgroundColor='red';
// })
// button.addEventListener('mouseout',()=>{
//     btn.style.backgroundColor='white';
// }
// )
// function btnclickreplace (){
//     replace.innerText="Replaced after clicking the button";
// };
// button.addEventListener('click',btnclickreplace)

//-----------------------------------------------------------------------------------------//event

// button.addEventListener('click',function (event){
//     console.log(event);
//     console.log(event.target);
//     console.log(event.target.innerText);
//     console.log(event.type);
//     console.log(event.clientX);
//     console.log(event.clientY);
// })
// let input = document.getElementById("email");

// input.addEventListener("keydown", function(event){
//     console.log(event.key);
// });

// form.addEventListener('submit',(event)=>{
//     event.preventDefault();
// })

// parent.addEventListener("click", function(){
//     console.log("Parent");
// });

// child.addEventListener("click", function(event){
//     event.stopPropagation();
//     console.log("Child");
// });

//-----------------------------------------------------------------------------------------//EVENTBUBBLING,CAPTURING

// document.body.addEventListener("click", () => {
//     console.log("Body");
// },true);

// box3.addEventListener("click", () => {
//     console.log("Box");
// },true);

// btn3.addEventListener("click", () => {
//     console.log("Button");
// },true);
//-----------------------------------------------------------------------------------------//EVENTDELEGATION

// let list = document.getElementById("list1");
// let item=document.createElement('li')
// item.innerText='Banana'
// list.appendChild(item);
// list.addEventListener("click", function(event){

//     console.log(event.target.innerText);

// });

//-----------------------------------------------------------------------------------------//CLASSLIST
// let text=document.getElementById("text5");

// document.getElementById("add").onclick=function(){
//     text.classList.add("red");
// }

// document.getElementById("remove").onclick=function(){
//     text.classList.remove("red");
// }

// document.getElementById("toggle").onclick=function(){
//     text.classList.toggle("red");
// }

// document.getElementById("replace").onclick=function(){
//     text.classList.replace("red","blue");
// }
//-----------------------------------------------------------------------------------------//BEFORE-AFTER-REPLACE-CLONE
// let para = document.getElementById("para");

// let heading=document.createElement('h1')
// heading.innerText="Before"

// para.before(heading)

// let heading1=document.createElement('h1')
// heading1.innerText='After'
// para.after(heading1)

// let heading2=document.createElement('h1')
// heading2.innerText='Replacing'
// para.replaceWith(heading2)

// let copy=para.cloneNode(true)
// document.body.appendChild(copy)


