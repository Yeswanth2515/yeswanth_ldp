import { useMemo, useState } from "react";

function UseMemoDemo() {
  const [count, setCount] = useState(0);

  const expensiveCalculation = () => {
    console.log("Expensive Calculation Running...");

    let sum = 0;

    for (let i = 0; i < 1000000000; i++) {
      sum += i;
    }

    return sum;
  };

  const result = useMemo(() => {
    return expensiveCalculation();
  }, []);

  return (
    <>
      <h2>useMemo Demo</h2>

      <p>Count: {count}</p>

      <p>Result: {result}</p>

      <button onClick={() => setCount(count + 1)}>
        Increment
      </button>
    </>
  );
}

export default UseMemoDemo;