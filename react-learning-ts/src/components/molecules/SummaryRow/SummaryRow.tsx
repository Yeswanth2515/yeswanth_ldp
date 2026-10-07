import "./SummaryRow.css";
type SummaryRowProps = {
  label: string;
  value: string;
};
function SummaryRow({ label, value }: SummaryRowProps) {
  return (
    <div className="summary-row">
      <span className="label">{label}</span>
      <span className="value">{value}</span>
    </div>
  );
}
export default SummaryRow;