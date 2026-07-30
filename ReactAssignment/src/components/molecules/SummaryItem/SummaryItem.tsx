import { Stack } from "@mui/material";
import Typography from "../../atoms/Typography/Typography";

type SummaryItemProps= {
  label: string;
  value: string;
}

const SummaryItem = ({
  label,
  value,
}: SummaryItemProps) => {
  return (
    <Stack
      direction="row"
      sx={{alignItems:"center",justifyContent:"space-between"}}
    >
      <Typography variant="body2" sx={{color:"text.secondary"}}>
        {label}
      </Typography>

      <Typography variant="body2" sx={{color:"text.primary"}} >
        {value}
      </Typography>
    </Stack>
  );
};

export default SummaryItem;