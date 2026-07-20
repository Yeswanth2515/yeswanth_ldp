type WelcomeProps={
    name:string;
    age:number;
}
function Welcome({name="Yeswanth",age}:WelcomeProps){
    return(
        <>
        <h1>Hi {name} Your age is {age}</h1>
        </>
    )
}
export default Welcome;
// type Employee={
//     id:number;
//     name:string;
//     age?:number;
// }
// type WelcomeProps={
//     employee:Employee
// }
// function Welcome({employee}:WelcomeProps){
//     const {id,name,age}=employee;
//     return(
//         <h1>HI {name} your id is:{id} and your age is {age}</h1>
//     )
// }
// export default Welcome;
// type WelcomeProps={
//     skills:string[];
// }
// function Welcome({skills}:WelcomeProps){
//     return(
//         <ul>
//             {skills.map((skill)=>(<li>{skill}</li>))}
//         </ul>
//     )
// }
// export default Welcome;
// type WelcomeProps={
//     onClick:()=>void;
// }
// function Welcome({onClick}:WelcomeProps){
//     return(
//         <button onClick={onClick}>Click Me</button>
//     )
// }
// export default Welcome
