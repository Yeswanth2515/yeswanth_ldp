import type { Meta } from "@storybook/react";
import type { StoryObj } from "@storybook/react";
import {fn} from "storybook/test";
import Button from "./Button";
// import { useState } from "react";

const meta: Meta<typeof Button> = {
    component: Button,
    title: "Atoms/Button",
    tags:["autodocs"],
    args:{
        // onClick:()=>alert("Button clicked from storybook")
        onClick:fn()
    },
    argTypes: {
    variant: {
      control: "select",
      options: ["primary", "secondary", "danger"],
    },
  },
};

export default meta;
type Story = StoryObj<typeof meta>;
export const Primary: Story = {
    args: {
        label: "Login",
        variant: "primary",
    },
};
export const Secondary: Story = {
    args: {
        label: "Cancel",
        variant: "secondary",
    },
};
export const Danger: Story = {
    args: {
        label: "Delete",
        variant: "danger",
    },
};
// export const Counter:Story={
//     render:()=>{
//         const[count,setCount]=useState(0);
//         return (
//         <Button label={`Count : ${count}`}
//         onClick={()=>setCount(count+1)}/>
//     );
//     },
// }
