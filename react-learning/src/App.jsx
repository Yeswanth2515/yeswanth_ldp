import "./App.css";
import Home from "./pages/Home";

function App() {
  return (
    <div>
      <Home />
    </div>
  );
}
export default App;
// import DisplayTeam from "./components/teamdetails";
// import ComponentOne from "./components/component1";
// import ComponentTwo from "./components/component2";
// import MyDetails from "./components/myinfo";
// import { team } from "./data/data";
// import Card from "./components/card";
// import Button from "./components/button";
// import StatesDemo from "./components/statesdemo";
// function App() {
//   function handleClick() {
//     alert("Button Clicked");
//   }
//   function showStudent(name) {
//     alert(name);
//   }
// return (
//   <div>
//       <StatesDemo />
//       <ComponentOne />
//       <Button onButtonClick={handleClick} />
//       <button
//         onClick={() => {
//           showStudent("Yeswanth");
//         }}
//       >
//         Yeswanth
//       </button>
//       <button
//         onClick={() => {
//           showStudent("Zemoso");
//         }}
//       >
//         Zemoso
//       </button>
//       <MyDetails />
//       {team.map((item) => {
//         return <DisplayTeam key={item.id} name={item.name} role={item.role} />;
//       })}
//       <ComponentTwo />
//       <Card>
//         <h2>Student Details</h2>
//         <p>Name: Yeswanth</p>
//       </Card>
//       <Card>
//         <h2>Product Details</h2>
//         <p>Product: Laptop</p>
//       </Card>
//     </div>
//   );
// }
