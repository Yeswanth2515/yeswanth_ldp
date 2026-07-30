import useCounter from "./useCounter";

function CounterDemo() {

  const {
    count,
    increment,
    decrement,
    reset,
  } = useCounter();

  return (
    <>
      <h2>Custom Hook Demo</h2>

      <h3>{count}</h3>

      <button onClick={increment}>
        Increment
      </button>

      <button onClick={decrement}>
        Decrement
      </button>

      <button onClick={reset}>
        Reset
      </button>
    </>
  );
}

export default CounterDemo;
