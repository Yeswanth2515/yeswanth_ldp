import { Button, Paper, Typography } from "@mui/material";
import { Link } from "react-router-dom";

const NotFound = () => {
  return (
    <Paper sx={{ p: 4 }}>
      <Typography
        variant="h3"
        color="error"
        gutterBottom
      >
        404
      </Typography>

      <Typography sx={{mb:3}}>
        Page Not Found
      </Typography>

      <Button
        component={Link}
        to="/"
        variant="contained"
      >
        Go Home
      </Button>
    </Paper>
  );
};

export default NotFound;