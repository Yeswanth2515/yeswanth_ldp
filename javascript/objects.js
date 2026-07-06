//  let phone={
//     brand:"A",
//     model:"B",
//    storage:128
// };
// console.log(phone)
// let student = {
//     name: "Rahul",
//     age: 20
// };

// let x = "name";

// console.log(student.x);
// console.log(student[x]);
// console.log(student["x"]);
// let employee = {
//     id: 101,
//     name: "Amit",
//     department: "IT"
// };

// employee.salary = 60000;

// employee.department = "Development";

// delete employee.id;

// console.log(employee);
// let person = {
//     name: "Rahul",
//     age: 20,

//     sayHi: function () {
//         console.log("Hi");
//     }
// };

// console.log(person);
// let student = {
//     name: "Yeswanth",

//     greet() {
//         console.log("Hello " + this.name);
//     }
// };
// student.name="Rahul";
// student.greet();
// let mobile = {
//     brand: "Samsung",

//     show() {
//         console.log(this.brand);
//     }
// };

// mobile.brand = "Apple";

// mobile.show();
// let student1 = {
//     name: "Yeswanth",
//     age: 21
// };

// let student2 = {
//     ...student1
// };

// student2.name = "Rahul";

// console.log(student2.age);
// console.log(student2.name);
// let student1 = {
//     name: "Yeswanth",
//     marks: {
//         math: 95
//     }
// };

// let student2 = {
//     ...student1
// };

// student2.name = "Rahul";
// student2.marks.math = 100;

// console.log(student1);
// console.log(student2);
// let employee1 = {
//     name: "Alice",
//     salary: 50000
// };

// let employee2 = {
//     ...employee1
// };

// employee2.salary = 70000;

// console.log(employee1.salary);
// console.log(employee2.salary);

// let numbers=[1,2,3,4]
// let [first,...remaining]=numbers
// console.log(first)
// console.log(remaining)


// let student5 = {
//     name: "Yeswanth",
//     age: 21,
//     branch: "AI & DS"
// };

// console.log(Object.keys(student5));

// let keys = Object.keys(student5);

// for (let key of keys) {
//     console.log(key, student5[key]);
// }

// console.log(Object.entries(student5));

// let copy = Object.assign({}, student5);

// console.log(copy);
// function Student(name, age, branch) {
//     this.name = name;
//     this.age = age;
//     this.branch = branch;
//     Student.prototype.greet=function() {
//         console.log('He is '+this.name)
//     }
// }
// let student1=new Student("a",20,"c")
// console.log(student1.greet())


// let a = 10;

// function test() {

//     let b = 20;

//     console.log(a);

//     console.log(b);

// }

// test();

// console.log(a);

// console.log(b);
// let x = 10;
// function printX() {
//     console.log(x);
// }
// function test() {
//     let x = 50;
//     printX();
// }
// test();
// function outer(){
//     let x=100;
//     function inner(){
//         console.log(x)
//     }
//     return inner;
// }
// let myfunc = outer();
// myfunc();

// function greet(name){
//     console.log("Hello "+name)
// }
// function test(callback){
//     callback("Yeswanth")
// }

// test(greet);
// function welcome(callback){
//     callback();
// }
// welcome(()=>{console.log("hi")});


// (function() {console.log("Hello")})();


// const person1 = {
//     name: "Yeswanth"
// };

// const person2 = {
//     name: "Rahul"
// };
// const name="BBB"
// function greet() {
//     console.log(this.name);
// }
// person1.greet=greet;
// person1.greet()

function hi(callback){
    return console.log("Hi "+callback())
}
function name(){
    return "Yeswanth"
}
hi(name);



const concat=(fn,ln)=>{
    console.log(fn[0]+ln[0])
}
concat('Yes','No');