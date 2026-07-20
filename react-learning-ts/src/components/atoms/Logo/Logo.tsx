import "./Logo.css";
type LogoProps={
    name:string;
    variant?:"primary"|"secondary";
}
function Logo({name,variant="primary"}:LogoProps){
    return <h2 className={`Logo logo-${variant}`}>{name}</h2>;
}

export default Logo;