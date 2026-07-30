import { Stack } from "@mui/material";
import InfoOutlinedIcon from "@mui/icons-material/InfoOutlined";

import Typography from "../../atoms/Typography/Typography";

const ContractHeader = () => {
  return (
    <Stack
      direction="row"
      spacing={1}
      sx={{
        alignItems: "center",
      }}
    >
      <Typography variant="h6">
        Your Contracts
      </Typography>

      <InfoOutlinedIcon fontSize="small" sx={{color:"text.secondary"}} />
    </Stack>
  );
};

export default ContractHeader;