import { Stack } from "@mui/material";

import Slider from "../../atoms/Slider/Slider";
import Typography from "../../atoms/Typography/Typography";
import Button from "../../atoms/Button/Button";

type SliderSectionProps = {
  value: number;
  onChange: (value: number) => void;
};

const MAX_AMOUNT = 880000;

const SliderSection = ({
  value,
  onChange,
}: SliderSectionProps) => {
  return (
    <Stack spacing={1}>
      <Stack
        direction="row"
        sx={{
          justifyContent: "space-between",
          alignItems: "center",
        }}
      >
        <Typography
          variant="body2"
          sx={{ color: "text.secondary" }}
        >
          Slide to autoselect
        </Typography>

        <Button
          variant="contained"
          disabled={value===0}
          sx={{
            color: "text.secondary",
          }}
          onClick={() => onChange(0)}
        >
          Reset
        </Button>
      </Stack>

      <Slider
        value={value}
        min={0}
        max={MAX_AMOUNT}
        step={1000}
        onChange={(_, newValue) => onChange(newValue as number)}
      />

      <Typography
        variant="body2"
        sx={{ color: "text.secondary" }}
      >
        <Typography
          component="span"
          variant="body2"
          sx={{ color: "primary.main" }}
        >
          $
          {value.toLocaleString(undefined, {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2,
          })}
        </Typography>{" "}
        selected of {" "}
        <Typography component="span" variant="body2" sx={{color:"text.primary"}}>
        ${MAX_AMOUNT.toLocaleString(undefined, {
          minimumFractionDigits: 2,
          maximumFractionDigits: 2,
        })}
        </Typography>
      </Typography>
    </Stack>
  );
};

export default SliderSection;