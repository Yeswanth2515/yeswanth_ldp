import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import Button from "./Button";

describe("Button", () => {
  it("renders the Home button", () => {
    render(<Button>Home</Button>);

    expect(
      screen.getByRole("button", {
        name: "Home",
      })
    ).toBeInTheDocument();
  });

  it("renders the Cash Acceleration button", () => {
    render(<Button>Cash Acceleration</Button>);

    expect(
      screen.getByRole("button", {
        name: "Cash Acceleration",
      })
    ).toBeInTheDocument();
  });

  it("renders the Watch How To button", () => {
    render(<Button>Watch How To</Button>);

    expect(
      screen.getByRole("button", {
        name: "Watch How To",
      })
    ).toBeInTheDocument();
  });

  it("renders the Back button", () => {
    render(<Button>Back</Button>);

    expect(
      screen.getByRole("button", {
        name: "Back",
      })
    ).toBeInTheDocument();
  });

  it("renders the Review Your Credit button", () => {
    render(<Button>Review Your Credit</Button>);

    expect(
      screen.getByRole("button", {
        name: "Review Your Credit",
      })
    ).toBeInTheDocument();
  });

  it("renders the Reset button as disabled", () => {
    render(<Button disabled>Reset</Button>);

    expect(
      screen.getByRole("button", {
        name: "Reset",
      })
    ).toBeDisabled();
  });

  it("calls the onClick handler when the Reset button is clicked", async () => {
    const handleClick = vi.fn();
    const user = userEvent.setup();

    render(
      <Button onClick={handleClick}>
        Reset
      </Button>
    );

    await user.click(
      screen.getByRole("button", {
        name: "Reset",
      })
    );

    expect(handleClick).toHaveBeenCalledTimes(1);
  });
});



