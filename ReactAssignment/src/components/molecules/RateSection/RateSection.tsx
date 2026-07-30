import { Stack } from "@mui/material";

import Typography from "../../atoms/Typography/Typography";

type RateSectionProps = {
  rate: string;
  amount: string;
}

const RateSection = ({
  rate,
  amount,
}: RateSectionProps) => {
  return (
    <Stack
      direction="row"
      sx={{ justifyContent:"space-between",
      alignItems:"center"}}
     
    >
      <Typography variant="body2" sx={{color:"text.secondary"}}>
        Rate %
      </Typography>

      <Stack
        direction="row"
        spacing={2}
        sx={{alignItems:"center"}}
      >
        <Typography variant="body2" sx={{color:"text.secondary"}}>
          ({rate})
        </Typography>

        <Typography variant="body2">
          {amount}
        </Typography>
      </Stack>
    </Stack>
  );
};

export default RateSection;