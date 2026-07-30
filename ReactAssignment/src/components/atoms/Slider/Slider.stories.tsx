import type { Meta, StoryObj } from "@storybook/react-vite";
import Slider from "./Slider";

const meta: Meta<typeof Slider> = {
  title: "Atoms/Slider",
  component: Slider,
};

export default meta;

type Story = StoryObj<typeof Slider>;

export const Default: Story = {
  args: {
    value: 100,
    min: 0,
    max: 880000,
  },
};