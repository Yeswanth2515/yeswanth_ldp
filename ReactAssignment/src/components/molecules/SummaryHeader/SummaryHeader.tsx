import { Stack } from "@mui/material";
import InfoOutlinedIcon from "@mui/icons-material/InfoOutlined";

import Typography from "../../atoms/Typography/Typography";

const SummaryHeader = () => {
  return (
    <Stack
      direction="row"
      spacing={1}
      sx={{alignItems:"center"}}
    >
      <Typography variant="h6" color="text.primary">
        Summary
      </Typography>

      <InfoOutlinedIcon fontSize="small" sx={{color:"text.secondary"}}/>
    </Stack>
  );
};

export default SummaryHeader;