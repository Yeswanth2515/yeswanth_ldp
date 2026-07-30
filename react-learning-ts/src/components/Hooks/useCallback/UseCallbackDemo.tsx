import { useCallback, useState } from "react";

function UseCallbackDemo() {
  const [count, setCount] = useState(0);

  const handleClick = useCallback(() => {
    console.log("Hello");
  }, []);

  console.log("Component Rendered");
  return (
    <>
      <h2>{count}</h2>

      <button onClick={() => setCount(count + 1)}>
        Increment
      </button>

      <button onClick={handleClick}>
        Say Hello
      </button>
    </>
  );
}

export default UseCallbackDemo;