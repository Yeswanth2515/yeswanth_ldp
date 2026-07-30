import { useState } from "react";

function KeyboardEventsDemo() {
  const [message, setMessage] = useState("");

  return (
    <div>
      <h2>Keyboard Events Demo</h2>

      <input
        type="text"
        onKeyDown={(e) => setMessage(`Key Down: ${e.key}`)}
        onKeyUp={(e) => setMessage(`Key Up: ${e.key}`)}
      />

      <p>{message}</p>
    </div>
  );
}

export default KeyboardEventsDemo;