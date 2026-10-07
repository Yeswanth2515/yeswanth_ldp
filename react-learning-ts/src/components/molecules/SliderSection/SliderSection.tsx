import "./SliderSection.css";
type SliderSectionProps = {
  value: number;
  onChange: (value: number) => void;
  onReset: () => void;
};
function SliderSection({
  value,
  onChange,
  onReset,
}: SliderSectionProps) {
  return (
    <div className="slider-section">
      <div className="slider-header">
        <span className="slider-title">Slide to Auto Select</span>
        <button className="reset-btn" onClick={onReset}>
          Reset
        </button>
      </div>

      <input
        type="range"
        min={0}
        max={880000}
        step={100}
        value={value}
        onChange={(e) => onChange(Number(e.target.value))}
      />
      <p className="selected-amount">
        ${value.toLocaleString()} selected of $880,000.00
      </p>
    </div>
  );
}
export default SliderSection;