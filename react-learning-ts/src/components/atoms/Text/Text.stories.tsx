import {Meta,StoryObj} from "@storybook/react-vite";
import Text from "./Text";

const meta:Meta<typeof Text>={
   title:"Atoms/Text",
   component:Text,
   argTypes:{
   variant:{
        control:"select",
        options:["primary","secondary"],
    },
   }
}
export default meta;
type Story=StoryObj<typeof meta>;
export const Primary:Story={
    args:{
        variant:"primary",
    },
    
}
export const Secondary:Story={
    args:{
        variant:"secondary",
    }
}