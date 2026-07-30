import { Button, Paper, Stack, Typography } from "@mui/material";
import { useNavigate } from "react-router-dom";

const UseNavigate = () => {
  const navigate = useNavigate();

  return (
    <Paper sx={{ p: 4 }}>
      <Typography variant="h4" gutterBottom>
        useNavigate Demo
      </Typography>

      <Stack direction="row" spacing={2}>
        <Button
          variant="contained"
          onClick={() => navigate("/")}
        >
          Go Home
        </Button>

        <Button
          variant="contained"
          onClick={() => navigate("/link")}
        >
          Go Link
        </Button>

        <Button
          variant="contained"
          onClick={() => navigate(-1)}
        >
          Go Back
        </Button>

        <Button
          variant="contained"
          onClick={() => navigate("/use-location", { replace: true })}
        >
          Replace
        </Button>
      </Stack>
    </Paper>
  );
};

export default UseNavigate;