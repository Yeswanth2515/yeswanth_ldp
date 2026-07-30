import { render, screen } from "@testing-library/react";
import Checkbox from "./Checkbox";

describe("Checkbox", () => {
  it("renders a checked checkbox", () => {
    render(<Checkbox checked />);

    expect(
      screen.getByRole("checkbox")
    ).toBeChecked();
  });

  it("renders an unchecked checkbox", () => {
    render(<Checkbox checked={false} />);

    expect(
      screen.getByRole("checkbox")
    ).not.toBeChecked();
  });
});