import { useRef } from "react";

function UncontrolledComponentDemo() {
  const nameRef = useRef<HTMLInputElement>(null);

  const handleClick = () => {
    console.log(nameRef.current?.value);
  };

  return (
    <div>
      <h2>Uncontrolled Component</h2>

      <input
        type="text"
        placeholder="Enter your name"
        ref={nameRef}
      />

      <button onClick={handleClick}>
        Show Name In Console
      </button>
    </div>
  );
}

export default UncontrolledComponentDemo;