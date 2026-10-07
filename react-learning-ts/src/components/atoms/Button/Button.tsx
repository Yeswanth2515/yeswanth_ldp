import "./Button.css";

type ButtonProps = {
  label: string;
  variant?: "primary" | "secondary" | "danger";
  onClick?:()=>void;
};

function Button({ label,variant = "secondary",onClick}: ButtonProps) {
  return <button className={`button button-${variant}`}onClick={onClick}>{label}</button>;
}

export default Button;