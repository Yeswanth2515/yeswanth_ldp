import {Meta,StoryObj} from "@storybook/react-vite";
import Logo from "./Logo";

const meta:Meta<typeof Logo>={
    title:"Atoms/Logo",
    component:Logo,
    argTypes: {
    variant: {
      control: "select",
      options: ["primary", "secondary"],
    },
  },
}
export default meta;
type Story=StoryObj<typeof meta>
export const Primary:Story={
    args:{
        name:"Developer Intern",
        variant:"primary",
    },
    
}
export const Secondary:Story={
    args:{
        name:"Hyderabad",
        variant:"secondary",
    },
}