import "./PaymentDetails.css";
import SummaryRow from "../SummaryRow/SummaryRow";
function PaymentDetails() {
  return (
    <div className="payment-details">
      <SummaryRow
        label="Pay back amount"
        value="$288,003.30"
      />
      <SummaryRow
        label="Rate %"
        value="(12.00%) $34,560.56"
      />
    </div>
  );
}
export default PaymentDetails;
