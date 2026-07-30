import "./Chip.css";

type ChipProps = {
  label: string;
  variant?: "success" | "warning" | "danger";
};

function Chip({ label, variant = "success" }: ChipProps) {
  return (
    <span className={`chip chip-${variant}`}>
      {label}
    </span>
  );
}

export default Chip;