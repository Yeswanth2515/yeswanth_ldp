function FormEventsDemo() {
  return (
    <>
    <h2>Form Events Demo</h2>
    <form onSubmit={() => console.log("Form Submitted")}>
      <input
        type="text"
        placeholder="Enter your name"
        onChange={(e) => console.log("Typing:", e.target.value)}
        onFocus={() => console.log("Input Focused")}
        onBlur={() => console.log("Input Lost Focus")}
      />

      <br />
      <br />

      <button type="submit">Submit</button>
    </form>
    </>
  );
}

export default FormEventsDemo;