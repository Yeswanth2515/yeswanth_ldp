import {Meta,StoryObj} from "@storybook/react-vite";
import Footer from "./Footer";


const meta:Meta<typeof Footer>={
    title:"Atoms/Footer",
    component:Footer,
    argTypes:{
        variant:{
            control:"select",
            options:["primary","secondary"]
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