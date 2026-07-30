import { render, screen } from "@testing-library/react";
import Slider from "./Slider";

describe("Slider", () => {
  it("renders the slider", () => {
    render(
      <Slider
        value={100}
        min={0}
        max={880000}
      />
    );

    const slider = screen.getByRole("slider");

    expect(slider).toBeInTheDocument();
    expect(slider).toHaveAttribute("aria-valuenow", "100");
    expect(slider).toHaveAttribute("aria-valuemin", "0");
    expect(slider).toHaveAttribute("aria-valuemax", "880000");
  });
});