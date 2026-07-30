import { Button, Paper, Stack, Typography } from "@mui/material";
import { useNavigate } from "react-router-dom";

const UseParams = () => {
  const navigate = useNavigate();

  return (
    <Paper sx={{ p: 4 }}>
      <Typography variant="h4" gutterBottom>
        useParams Demo
      </Typography>

      <Typography sx={{mb:3}}>
        Click any button to navigate with a route parameter.
      </Typography>

      <Stack direction="row" spacing={2}>
        <Button
          variant="contained"
          onClick={() => navigate("/contract/101")}
        >
          Contract 101
        </Button>

        <Button
          variant="contained"
          onClick={() => navigate("/contract/500")}
        >
          Contract 500
        </Button>
      </Stack>
    </Paper>
  );
};

export default UseParams;