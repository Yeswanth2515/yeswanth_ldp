import type { Meta, StoryObj } from "@storybook/react-vite";
import Logo from "./Logo";
import logo from "../../../assets/logo.png";

const meta: Meta<typeof Logo> = {
  title: "Atoms/Logo",
  component: Logo,
};

export default meta;

type Story = StoryObj<typeof Logo>;

export const Default: Story = {
  args: {
    src: logo,
    alt: "Logo",
    width: 120,
  },
};