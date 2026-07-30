import { Link } from "react-router-dom";
import { Button, Paper, Stack, Typography } from "@mui/material";

const LinkDemo = () => {
  return (
    <Paper sx={{ p: 4 }}>
      <Typography variant="h4" gutterBottom>
        Link Demo
      </Typography>

      <Typography sx={{mb:3}}>
        Click any link below to navigate.
      </Typography>

      <Stack direction="row" spacing={2}>
        <Button component={Link} to="/" variant="contained">
          Home
        </Button>

        <Button
          component={Link}
          to="/use-location"
          variant="contained"
        >
          useLocation
        </Button>

        <Button
          component={Link}
          to="/contract/101"
          variant="contained"
        >
          Contract 101
        </Button>

        <Button
          component={Link}
          to="/random-page"
          variant="contained"
          color="error"
        >
          Invalid Route
        </Button>
      </Stack>
    </Paper>
  );
};

export default LinkDemo;