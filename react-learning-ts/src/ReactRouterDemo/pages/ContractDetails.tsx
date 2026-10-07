import { Paper, Typography } from "@mui/material";
import { useParams } from "react-router-dom";

const ContractDetails = () => {
  const { id } = useParams();

  return (
    <Paper sx={{ p: 4 }}>
      <Typography variant="h4" gutterBottom>
        Contract Details
      </Typography>

      <Typography variant="h6">
        Contract ID : {id}
      </Typography>
    </Paper>
  );
};

export default ContractDetails;