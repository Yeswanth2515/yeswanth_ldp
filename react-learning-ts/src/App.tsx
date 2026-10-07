// import './App.css'
// import Header from './components/Header'
// import Welcome from './components/Welcome'
// import Footer from './components/Footer'
// // import ClassHeader from './components/ClassHeader'
// import Sample from './components/SampleProps'

// function App(){
//   return (
//     <>
//       <Header/>
//     <Welcome/>
//     <Sample>
//       <h1>Using children prop</h1>
//     </Sample>
//     <Footer/>
//     </>
//   )
// }
// export default App;
// import Home from "./pages/Home";

// function App() {
//   return <Home />;
// }

// export default App;
// import ButtonMui from "./components/ButtonMui";
// import LinkMui from "./components/LinkMui";
// import Typography from "@mui/material/Typography";
// function App() {
  
//   return (
//     <>
//       <Typography variant="h3"align="center">
//         Main Heading
//       </Typography>
//       <Typography variant="subtitle1">Typography versions "Subtitle"</Typography>
//       <Typography variant="caption">Typography versions</Typography>

//       <hr></hr>
//       <Typography variant="h6">Buttons</Typography>
//       <ButtonMui/>
//       <hr></hr>
//       <Typography variant="h6">Links</Typography>
//       <LinkMui/>
//     </>
//   );
// }

// export default App;
// import CssBaseline from "@mui/material/CssBaseline";
// import LoginMui from "./LoginMui";

// function App() {
//   return (
//     <>
//       <CssBaseline />
//       <LoginMui />
//     </>
//   );
// }

// export default App;
// import Welcome from "./PropsPractice";
// function App(){
//   const employee = {
//     id: 10,
//     name: "Yeswanth",
    
// };
//   return(
//     <>
//     <Welcome employee={employee}/>   
//     </>

//   )
// }
//   const skills=[
//     "React",
//     "JavaScript",
//     "TypeScript"
//   ]
// import Welcome from "./PropsPractice";
// function App(){

//   return(
//     <Welcome skills={skills}/>
//   )
// }
// export default App;

// function App(){
//   function greet(){
//     alert("Hi i am alert")
//   }
//   return (
//     <Welcome onClick={greet}/>
//   )
// }
// import Welcome from "./PropsPractice";
// function App(){
//   return(
//     <Welcome age={20} />
//   )
// }
// export default App;

// import Button from "./components/ButtonProp";
// function App() {
//     function showMessage() {
//         alert("Hello from Parent!");
//     }
//     return (
//         <>
//             <h1>Function Props Example</h1>
//             <Button onClick={showMessage} />
//         </>
//     );
// }
// export default App;
// import Button from "./components/ButtonProp";
// function App() {
//     function deleteEmployee(id: number) {
//         alert(`Deleting Employee ${id}`);
//     }
//     return (
//         <>
//             <Button
//                 employeeId={101}
//                 onDelete={deleteEmployee}
//             />
//         </>
//     );
// }
// export default App;




// import Sample from "./components/SampleProps";
// function App(){
//   return(
//     <Sample>
//       <h1>Children</h1>
//       hello
//       123
//     </Sample>
//   )
// }
// export default App;

// import UserStatus from "./components/UserStatusProps";
// function App(){
//   return (
//     <UserStatus isLoggedIn={true}/>
//   )
// }
// export default App;
// import Button from "./components/ButtonProp";
// function App() {
//     const buttonProps = {
//         text: "Save",
//         color: "blue",
//         disabled:true
//     };
//     return (
//         <Button {...buttonProps} />
//     );
// }
// export default App;

// import StatesDemo from "./components/Hooks/Statesdemo";

// function App(){
//   return(
//     <StatesDemo/>
//   )
// }
// export default App;



// import UseStateDemo from "./components/Hooks/useStateDemo";
// function App(){
//   return (
//     <UseStateDemo/>

//   )
// }
// export default App;




// import UseRefDemo from "./components/Hooks/UseRefDemo";
// function App(){
//   return(
//     <UseRefDemo/>
//   )
// }
// export default App;

// import StateManagementAssignment from "./pages/StateManagement/StateManagement";

// function App() {
//   return <StateManagementAssignment />;
// }

// export default App;



// import SummaryLayout from "./components/templates/SummaryLayout/SummaryLayout";

// function App() {
//   return <SummaryLayout />;
// }

// export default App;


// import Filter from "./components/organisms/Filter/Filter";
// import { Card } from "@mui/material";
// function App() {
//     return(
//       <Card sx={{width:200}}>
//         <Filter />
//       </Card>
      
//     )
     
// }
// export default App;


// import UseContextDemo from "./components/Hooks/useContext/UseContextDemo";

// function App() {
//   return <UseContextDemo />;
// }

// export default App;

// import UseMemoDemo from "./components/Hooks/useMemo/UseMemoDemo";

// function App() {
//   return <UseMemoDemo />;
// }

// export default App;

// import UseCallbackDemo from "./components/Hooks/useCallback/UseCallbackDemo";

// function App() {
//   return <UseCallbackDemo />;
// }

// export default App;



// import CounterDemo from "./components/Hooks/CustomHooks/CounterDemo";

// function App() {
//   return <CounterDemo />;
// }

// export default App;

// import CounterWithReducer from "./components/Hooks/useReducer/CounterWithReducer";

// function App() {
//   return <CounterWithReducer />;
// }

// export default App;

// import MouseEventsDemo from "./components/EventManagementDemo.tsx/MouseEventsDemo";
// function App(){
//   return(
//     <MouseEventsDemo/>
//   )
// }
// export default App;


// import KeyboardEventsDemo from "./components/EventManagementDemo/KeyboardEventsDemo";
// function App(){
//   return(
//     <KeyboardEventsDemo/>
//   )
// }
// export default App;


// import KeyboardEventsDemo from "./components/EventManagementDemo/KeyboardEventsDemo";
// import MouseEventsDemo from "./components/EventManagementDemo/MouseEventsDemo";
// import FormEventsDemo from "./components/EventManagementDemo/FormEventsDemo";
// function App(){
//   return(
//     <>
//     <MouseEventsDemo/>
//     <KeyboardEventsDemo/>
//     <FormEventsDemo/>
//     </>
//   )
// }
// export default App;
// import ControlledComponentDemo from "./components/FormManagementDemo/ControlledComponentDemo";
// import UncontrolledComponentDemo from "./components/FormManagementDemo/UncontrolledComponentDemo";
// import FormValidationAndSubmissionDemo from "./components/FormManagementDemo/FormValidationAndSubmissionDemo";
// import ReactHookFormDemo from "./components/FormManagementDemo/ReactHookFormDemo";
// function App(){
//   return(
//     <>
//     <ControlledComponentDemo/>
//     <hr></hr>
//     <UncontrolledComponentDemo/>
//     <hr></hr>
//     <FormValidationAndSubmissionDemo/>
//     <hr></hr>
//     <ReactHookFormDemo/>
//     </>
//   )
// }
// export default App;


import ReactRouterDemo from "./ReactRouterDemo/ReactRouterDemo"; 

function App() {
  return <ReactRouterDemo />;
}

export default App;


// import AxiosDemo from "./ApiHandling/AxiosDemo";

// function App() {
//   return <AxiosDemo />;
// }

// export default App;



































































