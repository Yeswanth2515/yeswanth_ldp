import { useState } from "react";
import { Card, Stack } from "@mui/material";
import SummaryHeader from "../../molecules/SummaryHeader/SummaryHeader";
import SummaryItem from "../../molecules/SummaryItem/SummaryItem";
import SliderSection from "../../molecules/SliderSection/SliderSection";
import RateSection from "../../molecules/RateSection/RateSection";
import TotalPayableSection from "../../molecules/TotalPayableSection/TotalPayableSection";

const contractAmounts = [
  126000,
  89250,
  157500,
  107625,
  102900,
  63000,
];

const SummaryCard = () => {
  const [sliderValue, setSliderValue] = useState(0);

  let runningTotal = 0;
  let selectedContracts = 0;

  for (const amount of contractAmounts) {
    runningTotal += amount;

    if (sliderValue >= runningTotal) {
      selectedContracts++;
    } else {
      break;
    }
  }

  const paybackAmount = sliderValue;
  const totalPayable = sliderValue;

  return (
    <Card
      elevation={0}
      sx={{
        width: "100%",
        borderRadius: "16px",
        p: 2.5,
        bgcolor: "background.paper",
        color: "text.primary",
        boxShadow: "none",
      }}
    >
      <Stack spacing={3}>
        <SummaryHeader />

        <SummaryItem
          label="Term"
          value="12 Months"
        />

        <SummaryItem
          label="Selected Contracts"
          value={selectedContracts.toString()}
        />

        <SliderSection
          value={sliderValue}
          onChange={setSliderValue}
        />

        <SummaryItem
          label="Pay back amount"
          value={`$${paybackAmount.toLocaleString(undefined, {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2,
          })}`}
        />

        <RateSection
          rate="0.00%"
          amount="$0.00"
        />

        <TotalPayableSection
          amount={`$${totalPayable.toLocaleString(undefined, {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2,
          })}`}
        />


      </Stack>
    </Card>
  );
};

export default SummaryCard;