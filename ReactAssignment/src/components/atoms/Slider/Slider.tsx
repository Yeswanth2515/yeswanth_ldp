import { Slider as MuiSlider } from "@mui/material";
import type { SliderProps } from "@mui/material";

const Slider = (props: SliderProps) => {
  return <MuiSlider {...props} />;
};

export default Slider;