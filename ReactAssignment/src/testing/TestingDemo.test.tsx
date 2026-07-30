import { render, screen } from "@testing-library/react";
import TestingDemo from "./TestingDemo";
import userEvent from "@testing-library/user-event";

describe("Queries", () => {
  it("finds the Submit button using getByRole", () => {
    render(<TestingDemo />);
    const submitButton = screen.getByRole("button", {
      name: "Submit",
    });
    expect(submitButton).toBeInTheDocument();
  });


  it("finds the text using getByText",()=>{
    render(<TestingDemo/>);

    const heading=screen.getByText("React Testing Library Demo")
    expect(heading).toBeInTheDocument();
    });

  it("finds input using getByLabelText",()=>{
    render(<TestingDemo/>);
    const input=screen.getByLabelText("Username")
    expect(input).toBeInTheDocument();
  });

  it("finds input using getByDisplayValue", () => {
    render(<TestingDemo />);
    const input = screen.getByDisplayValue("Yeswanth");
    expect(input).toBeInTheDocument();
    });

  it("finds image using getByAltText", () => {
    render(<TestingDemo />);
    const image = screen.getByAltText("Company Logo");
    expect(image).toBeInTheDocument();
    });

  it("finds image by using getByRole",()=>{
    render(<TestingDemo/>);
    const image=screen.getByRole("img",{
        name:"Company Logo"
    })
    expect(image).toBeInTheDocument();
  })
  it("checks if the button is disabled", () => {
    render(<TestingDemo />);
    const button = screen.getByRole("button", {
        name: "Disabled Button",
    });
    expect(button).toBeDisabled();
  });
  it("checks the input value", () => {
    render(<TestingDemo />);
    const input = screen.getByLabelText("Username");
    expect(input).toHaveValue("Yeswanth");
    });

  it("checks image attributes", () => {
    render(<TestingDemo />);
    const image = screen.getByAltText("Company Logo");
    expect(image).toHaveAttribute("src", "/logo.png");
    expect(image).toHaveAttribute("width", "120");
    });

  it("does not show the message initially", () => {
    render(<TestingDemo />);
    const message = screen.queryByText(
    "Welcome to React Testing Library");
    expect(message).not.toBeInTheDocument();
    });

  it("shows the message after 2 seconds", async () => {
   render(<TestingDemo />);
   const user = userEvent.setup();
   await user.click(
     screen.getByRole("button", {
       name: "Show Message",
     })
   );
   const message = await screen.findByText(
     "Welcome to React Testing Library",
      {},
      { timeout: 3000 }
   );
   expect(message).toBeInTheDocument();
 });
});