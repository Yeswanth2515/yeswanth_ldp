//-------------------------------------------------------------------------------------------// ASYNCHRONOUS
//-------------------------------------------------------------------------------------------//setTimeout

// console.log("Start");

// setTimeout(()=>{
//     console.log('In progress')
// },2000);

// console.log("End");

//------------------------------------------------------------------------------------------//PROMISES
// let promise=new Promise((resolve,reject)=>{
//     resolve('succes')
// });
// console.log(promise);


// let promise1=new Promise((resolve,reject)=>{
//     setTimeout(()=>{
//         resolve('Downloaded');
//     },2000);
// });

// console.log('downloading');
// promise1.then((result)=>{
//     console.log(result)
// })
    

// let promise2=new Promise((resolve,reject)=>{
//     setTimeout(()=>{
//         reject('Failed downloading');
//     },3000);
// })
// console.log('Downloading')
// promise2.catch((result)=>{
//     console.log(result)
// })

// let promise3=new Promise((resolve,reject)=>{
    
//     setTimeout(()=>{
//         let success=false;
//         if(success){
//         resolve('Success')
//     }
//     else{
//         reject('failed')
//     }
//     },2000);
    
// })

// promise3.then((result)=>{
//     console.log(result)
// }).catch((result)=>{
//     console.log(result)
// }).finally(()=>{
//     console.log('Finally')
// })


// let promise=new Promise((resolve)=>{
//     resolve(10)
// })
//     promise.then((value)=>{
//         console.log(value)
//         return value+10;
//     }).then((value)=>{
//         console.log(value)
//         return value+10;
//     }).then((value)=>{
//         console.log(value)
//         return value+10;
//     });

// Promise.resolve(10).then((value)=>{
//     return new Promise((resolve)=>{
//         setTimeout(()=>{resolve(value+100)},3000)
//     })
// }).then((value)=>console.log(value))

//-------------------------------------------------------------------------------------------------ERRORHANDLING//
// Promise.resolve("Login").then((value)=>{
//     console.log(value)
//     throw new Error('Server error')
// }).then(()=>{console.log('Hi')}).catch((e)=>{console.log(e.message)})

//------------------------------------------------------------------------------------------------ASYNC//
// async function demo(){
//     return 10;
// }
// demo().then((value)=>{console.log(value)})

//------------------------------------------------------------------------------------------------AWAIT//
// async function getData(){
//     let result=await Promise.resolve('Java')
//     console.log(result)
// }
// getData()
//------------------------------------------------------------------------------------------------TRY-CATCH//

// function getData(){
//     return Promise.reject('failed')
// }

// async function give(){
//     try{
//         let result=await getData();
//         console.log(result)
//     }
//     catch(error){
//         console.log(error)
//     }
// }
// getData();


// function login() {
//     return Promise.resolve("Login Successful");
// }

// function getProfile() {
//     return Promise.resolve("Profile Loaded");
// }

// async function demo() {

//     try {

//         let loginResult = await login();
//         console.log(loginResult);

//         let profile = await getProfile();
//         console.log(profile);

//     } catch (error) {

//         console.log(error);

//     }

// }

// demo();


//------------------------------------------------------------------------------------------------ASSIGNMENT//
///////////////////////////////////////////////////////////////PROMISE///////
// function getData(uId) {
// return new Promise((resolve,reject)=>{setTimeout(() => {
// console.log("Fetched the data!");
// resolve("skc@gmail.com");
// }, 4000);
// });
// }

// console.log("start");
// getData("skc").then((email)=>{
//     console.log("Email id of the user id is: " + email);
//     console.log('end')
// });
//////////////////////////////////////////////CALLBACK///////////////
// function getData(uId, callback) {
//     setTimeout(() => {
//         console.log("Fetched the data!");
//         callback("skc@gmail.com");
//     }, 4000);
// }

// console.log("start");
// getData('skc',(email)=>{
//     console.log('Email is: '+email);
//     console.log('End')

// })

/////////////////////////////////////////////////ASYNC&AWAIT/////////////////////////
// function getData(uId){
//     return new Promise((resolve,reject)=>{
//         setTimeout(()=>{console.log("Fetched the data");
//         resolve('skc@gmail.com');},4000)
//     })
// }
// console.log("start")
// async function demo(){
//     let email=await getData("skc")
//     console.log('email is: '+email)
//     console.log('end')
// }
// demo();

///////////////////////////////ASYNCHRONOUS PRACTICE////////////////////////////

// function login(username) {
//     return new Promise((resolve, reject) => {

//         setTimeout(() => {
//             console.log("User Logged In");
//             resolve(username);
//         }, 2000);

   
//      });
// }

// async function welcome(){
//     let name=await login('yeswanth')
//     console.log("welcome "+name)
// }
// welcome();

////////////////////////////////////
// login('yeswanth').then((name)=>{console.log('Welcome '+name)})
///////////////////////////////////

// function login(username) {
//     return new Promise((resolve) => {
//         setTimeout(() => {
//             console.log("User Logged In");
//             resolve(username);
//         }, 2000);
//     });
// }

// function getProfile(username) {
//     return new Promise((resolve) => {
//         setTimeout(() => {
//             console.log("Profile Fetched");
//             resolve({
//                 username: username,
//                 age: 22
//             });
//         }, 2000);
//     });
// }


// async function details(){
//     let username=await login('Yeswanth')
//     let profile=await getProfile(username)
//     console.log("Username:", profile.username);
//     console.log("Age:", profile.age);
// }

// details();
/////////////////////////////////////////////////////////////////////////////////////////////////////////
// function getCity(){
//     return new Promise((resolve)=>{
//         setTimeout(()=>{
//             resolve('Hyderabad')
//         },2000)
//     })
// }
// function getWeather(city){
//     return new Promise((resolve)=>{
//         setTimeout(()=>{
//             resolve('sunny')
//         },2000)
//     })
// }
////////////////////////////////////////////////////////   THEN /////////////////////////////////////////////
// getCity().then((city)=>{
//     console.log(city)
//     return getWeather(city);
// }).then((weather)=>{
//     console.log(weather)
// })
//////////////////////////////////////////////  ASYNC/AWAIT ////////////////////////////////////////////////
// async function report(){
//     let city=await getCity();
//     console.log(city);
//     let report1=await getWeather(city)
//     console.log(report1)
// }
// report();
//////////////////////////////////////////////////////////////////////////////////////////////////////////

// function addToCart(){
//     return new Promise((resolve)=>{
//         setTimeout(()=>{
//             console.log('Item added')
//             resolve('Laptop')
//         },2000)
//     })
// }

// function applyCoupon(item){
//     return new Promise((resolve)=>{
//         setTimeout(()=>{
//             console.log('Coupon applied')
//             resolve('Coupon applied')
//         },2000)
//     })
// }
// function makePayment(item){
//     return new Promise((resolve)=>{
//         setTimeout(()=>{
//             console.log('Payment Succesfull')
//             resolve('Order confirmed')
//         },2000)
//     })
// }
/////////////////////////////////////////////////////////THEN///////////////////////////
// addToCart().then((item)=>{
//     return applyCoupon(item);
// }).then((coupon)=>{
//     return makePayment(coupon);
// }).then((stat)=>{
//     console.log(stat)
// })
///////////////////////////////////////////////////////ASYNC/AWAIT//////////////////////////////////
// async function order(){
//     let item=await addToCart();
//     let coupon=await applyCoupon(item);
//     let stat=await makePayment(coupon);
//     console.log(stat);
// }
// order();

/////////////////////////////////////////////////////////////////PROMISEMETHODS//////////////////////////////
// const promise1 = new Promise((resolve) => {
//     setTimeout(() => {
//         resolve("HTML");
//     }, 2000);
// });

// const promise2 = new Promise((resolve) => {
//     setTimeout(() => {
//         resolve("CSS");
//     }, 1000);
// });

// const promise3 = new Promise((resolve) => {
//     setTimeout(() => {
//         resolve("JavaScript");
//     }, 3000);
// });
///////////////////////////////////////////////////////////PROMISEALL////////////////////////////
// Promise.all([promise1, promise2, promise3])
//     .then((result) => {
//         console.log(result);
//     });
// /////////////////////////////////////////////////////////PROMISERACE////////////////////////////
// Promise.race([promise1, promise2, promise3])
//     .then((result) => {
//         console.log(result);
//     });
/////////////////////////////////////////////////////////////PROMISEANY/////////////////////
// const promise1 = new Promise((resolve, reject) => {
//     setTimeout(() => {
//         reject("Server A Failed");
//     }, 1000);
// });

// const promise2 = new Promise((resolve) => {
//     setTimeout(() => {
//         resolve("Server B Success");
//     }, 2000);
// });

// const promise3 = new Promise((resolve) => {
//     setTimeout(() => {
//         resolve("Server C Success");
//     }, 3000);
// });

// Promise.any([promise1, promise2, promise3])
//     .then((result) => {
//         console.log(result);
//     })
//     .catch((error) => {
//         console.log(error);
//     });
///////////////////////////////////////////////////////PROMISEALLSETTLED///////////////////////
// const promise1 = Promise.resolve("HTML");

// const promise2 = Promise.reject("CSS Error");

// const promise3 = Promise.resolve("JavaScript");

// Promise.allSettled([
//     promise1,
//     promise2,
//     promise3
// ])
// .then((results) => {
//     console.log(results);
// });
const likecnt=document.getElementById("likeCount")
const likeButtonn=document.getElementById('likeBtn')
let likes=0
likeButtonn.addEventListener('click',()=>{
    likes++;
    likecnt.textContent=`Likes:${likes}`
})

