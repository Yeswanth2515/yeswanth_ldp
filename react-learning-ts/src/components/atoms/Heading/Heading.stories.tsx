import type {Meta , StoryObj} from "@storybook/react-vite";
import Heading from "./Heading";

const meta:Meta<typeof Heading>={
    title:"Atoms/Heading",
    component:Heading,
    argTypes: {
    variant: {
      control: "select",
      options: ["primary", "secondary"],
    },
  },
}
export default meta;
type Story=StoryObj<typeof meta>;
export const Primary:Story={
    args: {
        title: "Zemoso",
        variant: "primary",
    },
}
export const Secondary:Story={
    args: {
        title: "Kotapati",
        variant: "secondary",
    },
}