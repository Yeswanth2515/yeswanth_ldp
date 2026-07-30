import { Stack } from "@mui/material";

import Divider from "../../atoms/Divider/Divider";
import Typography from "../../atoms/Typography/Typography";
import Button from "../../atoms/Button/Button";

type TotalPayableSectionProps = {
  amount: string;
};

const TotalPayableSection = ({
  amount,
}: TotalPayableSectionProps) => {
  return (
    <>
      <Divider />

      <Stack
        direction="row"
        sx={{
            justifyContent: "space-between",
            alignItems: "center",
            }}
        >
        <Typography variant="subtitle2" sx={{color:"text.secondary"}}>
          Total Payable
        </Typography>

        <Typography variant="subtitle2" sx={{fontSize:"1.5rem"}}>
          {amount}
        </Typography>

      </Stack>
        <Button
          variant="contained"
          sx={{height:"48px", borderRadius:"8px"}}
        >
          Review your credit
        </Button>
    </>
  );
};

export default TotalPayableSection;