import { render, screen } from "@testing-library/react";
import Typography from "./Typography";

describe("Typography", () => {
  it("renders the default typography", () => {
    render(
      <Typography variant="body1">
        Typography
      </Typography>
    );

    expect(
      screen.getByText("Typography")
    ).toBeInTheDocument();
  });

  it("renders the heading typography", () => {
    render(
      <Typography variant="h4">
        New Cash Kick
      </Typography>
    );

    expect(
      screen.getByText("New Cash Kick")
    ).toBeInTheDocument();
  });

  it("renders the subtitle typography", () => {
    render(
      <Typography variant="body2">
        Let's setup a new cash kick to power your SaaS
      </Typography>
    );

    expect(
      screen.getByText("Let's setup a new cash kick to power your SaaS")
    ).toBeInTheDocument();
  });

  it("renders the amount typography", () => {
    render(
      <Typography variant="h5">
        $880,000.00
      </Typography>
    );

    expect(
      screen.getByText("$880,000.00")
    ).toBeInTheDocument();
  });

  it("renders the caption typography", () => {
    render(
      <Typography variant="caption">
        12.0% fee
      </Typography>
    );

    expect(
      screen.getByText("12.0% fee")
    ).toBeInTheDocument();
  });
});