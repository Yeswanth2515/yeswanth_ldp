import { useContext } from "react";
import UserContext from "./UserContext";

function GrandChild() {
  const user = useContext(UserContext);

  return (
    <>
      <h4>GrandChild Component</h4>
      <p>Logged in User: {user}</p>
    </>
  );
}

export default GrandChild;