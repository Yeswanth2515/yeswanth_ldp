import { useState } from "react";
import "./SummaryCard.css";
import SummaryRow from "../../molecules/SummaryRow/SummaryRow";
import SliderSection from "../../molecules/SliderSection/SliderSection";
import PaymentDetails from "../../molecules/PaymentDetails/PaymentDetails";
function SummaryCard() {
  const [amount, setAmount] = useState(283442);
  const handleReset = () => {
    setAmount(0);
  };
  return (
    <div className="summary-card">
      <h2>Summary</h2>
      <SummaryRow
        label="Term"
        value="12 months"
      />
      <SummaryRow
        label="Selected Contracts"
        value="3"
      />
      <SliderSection
        value={amount}
        onChange={setAmount}
        onReset={handleReset}
      />
      <PaymentDetails />
      <hr />
      <div className="total-payout">
        <span className="total-label">Total Payout</span>
        <span className="total-value">$253,442.50</span>
      </div>
      <button className="review-btn">
        Review Your Credit
      </button>
    </div>
  );
}
export default SummaryCard;