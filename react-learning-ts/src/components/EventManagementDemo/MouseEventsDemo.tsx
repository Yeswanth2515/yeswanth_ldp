import { useState } from "react";

function MouseEventsDemo() {
  const [message, setMessage] = useState("Perform a mouse action");

  return (
    <div>
      <h2>Mouse Events Demo</h2>

      <p>{message}</p>

      <button onClick={() => setMessage("Button Clicked")}>
        Click Me
      </button>

      <br />
      <br />

      <button onDoubleClick={() => setMessage("Button Double Clicked")}>
        Double Click Me
      </button>

      <br />
      <br />

      <div
        onMouseEnter={() => setMessage("Mouse Entered the Box")}
        onMouseLeave={() => setMessage("Mouse Left the Box")}
      >
        Hover Over Me
      </div>

      <br />

      <button
        onMouseDown={() => setMessage("Mouse Button Pressed")}
        onMouseUp={() => setMessage("Mouse Button Released")}
      >
        Press and Release
      </button>
    </div>
  );
}

export default MouseEventsDemo;