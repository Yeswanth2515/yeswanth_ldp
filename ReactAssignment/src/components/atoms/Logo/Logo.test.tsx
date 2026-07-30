import { render, screen } from "@testing-library/react";
import Logo from "./Logo";
import logo from "../../../assets/logo.png";

describe("Logo", () => {
  it("renders the logo image", () => {
    render(
      <Logo
        src={logo}
        alt="Logo"
        width={120}
      />
    );

    const logoImage = screen.getByRole("img", {
      name: "Logo",
    });

    expect(logoImage).toBeInTheDocument();
    expect(logoImage).toHaveAttribute("src", logo);
    expect(logoImage).toHaveAttribute("alt", "Logo");
    expect(logoImage).toHaveAttribute("width", "120");
  });
});