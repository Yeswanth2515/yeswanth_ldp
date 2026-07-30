import type { Meta, StoryObj } from "@storybook/react-vite";
import Typography from "./Typography";

const meta: Meta<typeof Typography> = {
  title: "Atoms/Typography",
  component: Typography,
};

export default meta;

type Story = StoryObj<typeof Typography>;

export const Default: Story = {
  args: {
    variant: "body1",
    children: "Typography",
  },
};

export const Heading: Story = {
  args: {
    variant: "h4",
    children: "New Cash Kick",
  },
};

export const Subtitle: Story = {
  args: {
    variant: "body2",
    children: "Let's setup a new cash kick to power your SaaS",
  },
};

export const Amount: Story = {
  args: {
    variant: "h5",
    children: "$880,000.00",
  },
};

export const Caption: Story = {
  args: {
    variant: "caption",
    children: "12.0% fee",
  },
};