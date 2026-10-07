// import { useRef } from "react";
// function UseRefDemo() {
//     const countRef = useRef(0);
//     function handleClick() {
//         countRef.current++;
//         console.log(countRef.current);
//     }
//     return (
//         <button onClick={handleClick}>
//             {countRef.current}
//         </button>
//     );
// }
// export default UseRefDemo;



import { useRef } from "react";

function UseRefDemo() {
  const inputRef = useRef<HTMLInputElement>(null);

  function handleFocus() {
    inputRef.current?.focus();
    console.log(inputRef.current)
  }

  function handleClear() {
    if (inputRef.current) {
      inputRef.current.value = "";
      inputRef.current.focus();
    }
    console.log(inputRef.current)
  }

  function handleShowValue() {
        alert(inputRef.current?.value);
        console.log(inputRef.current)
  }

  return (
    <div>
      <h2>useRef DOM Example</h2>

      <input
        ref={inputRef}
        type="text"
        placeholder="Enter your name"
      />

      <br />
      <br />

      <button onClick={handleFocus}>
        Focus Input
      </button>

      <button onClick={handleClear}>
        Clear Input
      </button>

      <button onClick={handleShowValue}>
        Show Value
      </button>
    </div>
  );
}

export default UseRefDemo;