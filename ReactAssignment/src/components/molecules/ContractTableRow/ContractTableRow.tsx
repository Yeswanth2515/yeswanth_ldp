import { Box, Checkbox, Grid } from "@mui/material";

import Typography from "../../atoms/Typography/Typography";

type ContractTableRowProps = {
  contractName: string;
  type: string;
  perPayment: string;
  termLength: string;
  paybackAmount: string;
};

const ContractTableRow = ({
  contractName,
  type,
  perPayment,
  termLength,
  paybackAmount,
}: ContractTableRowProps) => {
  return (
    <Box
      sx={{
        width: "100%",
        px: 2,
        py: 1.5,
        borderBottom: "1px solid #2D2D2D",
        transition: "background-color 0.3s ease",
        cursor: "pointer",
        "&:hover": {
          backgroundColor: "action.hover",
        },
      }}
    >
      <Grid
        container
        sx={{
          alignItems: "center",
        }}
      >
        <Grid size={0.5}>
          <Checkbox />
        </Grid>

        <Grid size={2.5}>
          <Typography variant="body2">
            {contractName}
          </Typography>
        </Grid>

        <Grid size={2}>
          <Typography variant="body2" sx={{color:"text.secondary"}}>
            {type}
          </Typography>
        </Grid>

        <Grid size={2.5}>
          <Typography variant="body2" sx={{color:"text.secondary"}}>
            {perPayment}
          </Typography>
        </Grid>

        <Grid size={2}>
          <Box>
            <Typography variant="body2" sx={{color:"text.secondary"}}>
              {termLength}
            </Typography>

            <Typography variant="caption" sx={{color:"text.secondary"}}>
              12.0% fee
            </Typography>
          </Box>
        </Grid>

        <Grid size={2.5}>
          <Typography variant="body2" sx={{color:"text.secondary"}}>
            {paybackAmount}
          </Typography>
        </Grid>
      </Grid>
    </Box>
  );
};

export default ContractTableRow;