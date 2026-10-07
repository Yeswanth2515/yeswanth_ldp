import "./Text.css";
type TextProps={
    text:string;
    variant?:"primary"|"secondary";
}

function Text({text,variant="secondary"}:TextProps){
    return <p className={`Text text-${variant}`}>{text}</p>;
}

export default Text;