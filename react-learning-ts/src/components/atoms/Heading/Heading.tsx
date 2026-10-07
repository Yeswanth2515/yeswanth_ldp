import "./Heading.css";
type HeadingProps={
    title:string;
    variant?:"primary" | "secondary";
}

function Heading({title,variant="secondary"}:HeadingProps){
    return <h1 className={`h1 heading-${variant}`}>{title}</h1>;
}

export default Heading;