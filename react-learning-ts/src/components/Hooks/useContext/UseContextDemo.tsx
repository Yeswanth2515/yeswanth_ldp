import Parent from "./Parent";
import UserContext from "./UserContext";

function UseContextDemo() {
  const user = "Yeswanth";

  return (
    <UserContext.Provider value={user}>
      <Parent />
    </UserContext.Provider>
  );
}
export default UseContextDemo;